from pathlib import Path
import hashlib, json, os, sqlite3, sys, tempfile, unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from observability.redactor import redact,detect
from observability.tracer import trace
from router.cache import cache_key
from router.ledger import reserve,totals,import_usage
from guardrails.preflight import mcp_check,payload_check,child_check,gitleaks_check,run
from evals.gates.threat_model_check import check
from evals.gates.security_audit import scope_metadata_matches
from evals.gates.product_audit import local_url,run as product_run
from research.browser_router import choose_route,Route
from cli import main
class OpsTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.p=Path(self.temp.name)
    def tearDown(self): self.temp.cleanup()
    def put(self,path,data):
        f=self.p/path; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(json.dumps(data) if isinstance(data,dict) else data,encoding="utf-8"); return f
    def test_redactor(self):
        synthetic="persona"+"@"+"example.invalid "+"+27"+" 82 555 0101 "+"/home/"+"sample/private"
        self.assertEqual(set(detect(synthetic)),{"email","sa_phone"})
        r=redact(synthetic); self.assertNotIn("example.invalid",r); self.assertNotIn("/home",r)
    def test_id_card_secret_redaction(self):
        sample_id="900101"+"0123088"; card="4111"+" 1111 1111 1111"; secret="gh"+"p_"+"X"*20
        for x in (sample_id,card,secret):
            self.assertTrue(detect(x)); self.assertNotIn(x,redact(x))
    def test_trace_no_raw_payload(self):
        f=self.p/"trace.jsonl"
        trace(f,"website-studio","route","PLANNED")
        with self.assertRaises(ValueError): trace(f,"website-studio","free text","PASS")
        self.assertEqual(set(json.loads(f.read_text())),{"project","event","status","utc"})
    def test_cache(self):
        ref=hashlib.sha256(b"synthetic").hexdigest()
        a=cache_key("safe diagram",42,[ref],approved_non_sensitive=True)
        self.assertEqual(a,cache_key("safe diagram",42,[ref],approved_non_sensitive=True))
        self.assertNotEqual(a,cache_key("safe diagram",43,[ref],approved_non_sensitive=True))
        with self.assertRaises(ValueError): cache_key("sample"+"@example.invalid",42,approved_non_sensitive=True)
        with self.assertRaises(ValueError): cache_key("safe diagram",42)
    def test_mcp_gate(self):
        self.assertEqual(mcp_check(self.p)["status"],"FAIL")
        self.put(".mcp.json",{"mcpServers":{},"deny":["other"],"approvalRequired":True})
        self.assertEqual(mcp_check(self.p)["status"],"FAIL")
        self.put(".mcp.json",{"mcpServers":{},"deny":["*"],"approvalRequired":True})
        self.assertEqual(mcp_check(self.p)["status"],"PASS")
    def test_mcp_duplicate(self):
        self.put(".mcp.json",'{"mcpServers":{},"deny":["*"],"approvalRequired":true,"approvalRequired":false}')
        self.assertEqual(mcp_check(self.p)["status"],"FAIL")
    def test_payload_block(self):
        p=self.put("synthetic.txt","person"+"@example.invalid")
        self.assertEqual(payload_check(p)["status"],"FAIL")
        p.write_text("generic synthetic fixture")
        self.assertEqual(payload_check(p)["status"],"PASS")
    def reserve(self,**overrides):
        kwargs=dict(reservation_id="one",project="website-studio",run_id="run",episode_id="ep",model="local-text",tier="draft",cache_hit=False,units=1,usd="1.00")
        kwargs.update(overrides)
        return reserve(self.p/"ledger.sqlite",**kwargs)
    def test_zero_default_budget(self):
        self.assertEqual(self.reserve()["code"],"NO_VERIFIED_SPEND_APPROVAL")
        self.assertEqual(self.reserve(usd=0)["code"],"RESERVED")
        self.assertEqual(self.reserve(usd=0)["code"],"ALREADY_RESERVED")
    def test_run_budget(self):
        approval=dict(approval_verified=True,approval_ref="review-one",approved_cap_usd="100")
        self.assertEqual(self.reserve(usd="4",**approval)["code"],"RESERVED")
        self.assertEqual(self.reserve(reservation_id="two",usd="2",**approval)["code"],"BUDGET_LIMIT")
        self.assertEqual(self.reserve(usd="2",**approval)["code"],"ID_COLLISION")
    def test_episode_budget(self):
        approval=dict(approval_verified=True,approval_ref="review-one",approved_cap_usd="100")
        for i in range(3): self.assertEqual(self.reserve(reservation_id=f"r{i}",run_id=f"run{i}",usd="5",**approval)["code"],"RESERVED")
        self.assertEqual(self.reserve(reservation_id="more",run_id="another",usd="0.01",**approval)["code"],"BUDGET_LIMIT")
    def test_global_approved_cap(self):
        approval=dict(approval_verified=True,approval_ref="review-one",approved_cap_usd="2")
        self.assertEqual(self.reserve(usd="1.8",**approval)["code"],"RESERVED")
        self.assertEqual(self.reserve(reservation_id="two",usd="0.4",**approval)["code"],"BUDGET_LIMIT")
    def test_import_idempotence(self):
        p=self.p/"ledger.sqlite"
        export={"rows":[{"id":"run-one","usd":"1.23","units":7}]}
        import_usage(p,"ccusage","website-studio",export); import_usage(p,"ccusage","website-studio",export)
        self.assertEqual(totals(p),[{"project":"website-studio","records":1,"usd":"1.230000"}])
    def test_threat_model(self):
        self.assertEqual(check(self.p)["status"],"FAIL")
        self.put("docs/THREAT_MODEL.md","Trust boundaries\nData flows\nMitigations")
        self.assertEqual(check(self.p)["status"],"PASS")
    def test_child_review(self):
        script=self.put("scripts/check-rights.sh","exit 0\n")
        episode=self.put("episode.json",dict(age_band="B",subtitles_language="af",parental_consent_verified=True,rights_reviewed=True,rights_gate_passed=True,child_safety_reviewed=True))
        self.assertEqual(child_check(self.p,episode,None)["status"],"FAIL")
        digest=hashlib.sha256(script.read_bytes()).hexdigest()
        with patch("guardrails.preflight.run_suppressed",side_effect=AssertionError("target script must never execute")):
            self.assertEqual(child_check(self.p,episode,digest)["status"],"PASS")
        script.write_text("exit 1\n")
        self.assertEqual(child_check(self.p,episode,digest)["status"],"FAIL")
    def test_scanner_missing_fails(self):
        with patch("guardrails.preflight.shutil.which",return_value=None):
            self.assertEqual(gitleaks_check(self.p)["status"],"FAIL")
    def test_shallow_history_fails(self):
        (self.p/".git").mkdir()
        from types import SimpleNamespace
        with patch("guardrails.preflight.shutil.which",return_value="/synthetic/scanner"), patch("guardrails.preflight.subprocess.run",return_value=SimpleNamespace(returncode=0, stdout=b"true")):
            self.assertEqual(gitleaks_check(self.p)["code"],"SHALLOW_OR_UNVERIFIED_HISTORY")
    def test_product_audit_requires_sandbox_approval(self):
        self.assertEqual(product_run(["http://127.0.0.1:3000"],synthetic_only=True)["status"],"FAIL")
    def test_scope(self):
        self.put("docs/SECURITY_SCOPE.md","Status: APPROVED\nTarget: 127.0.0.1\nApprover: owner\n")
        self.assertTrue(scope_metadata_matches(self.p,"127.0.0.1"))
        self.assertFalse(scope_metadata_matches(self.p,"8.8.8.8"))
    def test_browser_refuses_remote_or_blocked(self):
        self.assertTrue(local_url("http://127.0.0.1:3000/"))
        self.assertFalse(local_url("https://example.invalid/"))
        self.assertEqual(choose_route("https://example.com/",public_authorized=True,robots_allowed=True,terms_allowed=True,dns_public_verified=True,status_code=403),Route.STOP)
    def test_cli_blocks_paid(self):
        args=["route","--project","bybel-cinema-studio","--model","kling_4_5_preview","--tier","final","--mode","C","--establishing-shot","--estimated-usd","1"]
        with patch("builtins.print"):
            self.assertEqual(main(args),1)
    def test_cli_local_dry_run(self):
        with patch("builtins.print"):
            self.assertEqual(main(["route","--project","website-studio","--model","local-text","--tier","draft"]),0)
if __name__=="__main__": unittest.main()
