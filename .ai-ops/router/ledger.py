"""Atomic, cents-independent reservation ledger. No provider is contacted.

An approval reference is not itself proof of approval. Paid adapter integration
requires an independently verified authorization and an approved nonzero cap.
Default effective spend is USD 0.
"""
from decimal import Decimal, InvalidOperation
import hashlib, json, os, sqlite3
from pathlib import Path
from common import config, project_ok, valid_marker
from observability.redactor import detect
MICRO=Decimal("1000000")
def money(value):
    try:
        d=Decimal(str(value))
        if not d.is_finite() or not 0<=d<=Decimal("1000000") or d*MICRO!=(d*MICRO).to_integral_value():
            raise ValueError("invalid amount")
        return int(d*MICRO)
    except (InvalidOperation,TypeError,OverflowError):
        raise ValueError("invalid amount")
def connect(path):
    path=Path(path)
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|getattr(os,"O_NOFOLLOW",0),0o600)
    os.close(fd)
    if path.is_symlink(): raise ValueError("ledger symlink")
    db=sqlite3.connect(path,timeout=15)
    db.execute("""CREATE TABLE IF NOT EXISTS spend(
        reservation_id TEXT PRIMARY KEY,project TEXT NOT NULL,run_id TEXT NOT NULL,
        episode_id TEXT,model TEXT NOT NULL,tier TEXT NOT NULL,
        cache_hit INTEGER NOT NULL,units INTEGER NOT NULL,usd_micro INTEGER NOT NULL,
        source TEXT NOT NULL DEFAULT 'reservation',created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    return db
def marker(v):
    if not valid_marker(v) or detect(v): raise ValueError("opaque safe ID required")
    return v
def registry_models():
    m=config("router/models.yaml")
    return set(m["local"])|set(m["video"]["draft"])|set(m["video"]["final"])
def reserve(path,*,reservation_id,project,run_id,episode_id,model,tier,cache_hit,units,usd,approved_cap_usd=0,approval_verified=False,approval_ref=None):
    project_ok(project)
    for v in (reservation_id,run_id): marker(v)
    if episode_id is not None: marker(episode_id)
    if model not in registry_models() or tier not in {"draft","final"}:
        raise ValueError("unregistered model or tier")
    if type(units) is not int or units<0 or type(cache_hit) is not bool:
        raise ValueError("invalid usage")
    cost=money(usd)
    if cache_hit and cost: raise ValueError("cache hits cannot incur paid call cost")
    defaults=config()["defaults"]
    cap=money(approved_cap_usd)
    if cost and (not approval_verified or not approval_ref or not valid_marker(approval_ref) or detect(approval_ref) or cap<=0):
        return {"status":"BLOCKED","code":"NO_VERIFIED_SPEND_APPROVAL"}
    with connect(path) as db:
        db.execute("BEGIN IMMEDIATE")
        row=db.execute("SELECT project,run_id,episode_id,model,tier,cache_hit,units,usd_micro FROM spend WHERE reservation_id=?",(reservation_id,)).fetchone()
        expected=(project,run_id,episode_id,model,tier,int(cache_hit),units,cost)
        if row is not None:
            return {"status":"PLANNED","code":"ALREADY_RESERVED"} if row==expected else {"status":"BLOCKED","code":"ID_COLLISION"}
        run=db.execute("SELECT COALESCE(SUM(usd_micro),0) FROM spend WHERE project=? AND run_id=?",(project,run_id)).fetchone()[0]
        ep=db.execute("SELECT COALESCE(SUM(usd_micro),0) FROM spend WHERE project=? AND episode_id=?",(project,episode_id)).fetchone()[0] if episode_id else 0
        total=db.execute("SELECT COALESCE(SUM(usd_micro),0) FROM spend WHERE source='reservation'").fetchone()[0]
        if cost and (cost+run>money(defaults["budget_usd_per_run"]) or (episode_id and cost+ep>money(defaults["max_budget_usd_per_episode"])) or cost+total>cap):
            return {"status":"BLOCKED","code":"BUDGET_LIMIT"}
        db.execute("INSERT INTO spend(reservation_id,project,run_id,episode_id,model,tier,cache_hit,units,usd_micro) VALUES(?,?,?,?,?,?,?,?,?)",
                   (reservation_id,*expected))
        return {"status":"PLANNED","code":"RESERVED"}
def totals(path):
    with connect(path) as db:
        rows=db.execute("SELECT project,COUNT(*),COALESCE(SUM(usd_micro),0) FROM spend GROUP BY project ORDER BY project").fetchall()
    return [{"project":project,"records":count,"usd":f"{Decimal(micro)/MICRO:.6f}"} for project,count,micro in rows]
def import_usage(path,source,project,export):
    """Import normalized aggregate-only historical rows; no raw vendor exports.
    Normalize locally to {"rows":[{"id":"opaque","usd":"0.25","units":3}]}.
    Historical imports never authorize spending.
    """
    project_ok(project)
    if source not in {"ccusage","codeburn"}: raise ValueError("unsupported source")
    if not isinstance(export,dict) or set(export)!={"rows"} or not isinstance(export["rows"],list):
        raise ValueError("normalized aggregate rows required")
    with connect(path) as db:
        db.execute("BEGIN IMMEDIATE")
        for row in export["rows"]:
            if not isinstance(row,dict) or set(row)!={"id","usd","units"} or type(row["units"]) is not int or row["units"]<0: raise ValueError("invalid aggregate row")
            marker(row["id"])
            identity=hashlib.sha256(f"{source}:{project}:{row['id']}".encode()).hexdigest()
            cost=money(row["usd"])
            old=db.execute("SELECT usd_micro,units FROM spend WHERE reservation_id=?",(identity,)).fetchone()
            if old is not None and old!=(cost,row["units"]): raise ValueError("conflicting import")
            db.execute("INSERT OR IGNORE INTO spend(reservation_id,project,run_id,model,tier,cache_hit,units,usd_micro,source) VALUES(?,?,?,?,?,?,?,?,?)",
                       (identity,project,"historical","local-text","draft",0,row["units"],cost,source))
