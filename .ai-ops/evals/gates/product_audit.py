"""Opt-in read-only loopback UI audit. Installs nothing and never submits forms.

A disabled button or empty href is a candidate issue, not proof of a broken
interaction. Human verification on synthetic fixtures remains required.
"""
from pathlib import Path
from urllib.parse import urlsplit
from common import report,summarize
def local_url(url,origin=None):
    try:
        p=urlsplit(url)
        if p.scheme not in {"http","https"} or p.hostname not in {"localhost","127.0.0.1","::1"} or p.username or p.password: return False
        if origin is not None and (p.scheme,p.hostname,p.port)!=(origin.scheme,origin.hostname,origin.port): return False
        return True
    except ValueError: return False
def run(urls,*,synthetic_only=False,local_sandbox_approved=False,axe_file=None):
    if not synthetic_only or not local_sandbox_approved or not urls or not all(local_url(u) for u in urls):
        return summarize([report("product-audit","FAIL","LOCAL_SYNTHETIC_SANDBOX_APPROVAL_REQUIRED")])
    # This flag records owner-reviewed sandbox scope; it is not isolation.
    # The operator must configure network/OS isolation before invoking this.
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return summarize([report("product-audit","WARN","PLAYWRIGHT_NOT_INSTALLED")])
    rows=[]
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            for i,url in enumerate(urls):
                origin=urlsplit(url)
                for name,size in [("desktop",{"width":1440,"height":900}),("mobile",{"width":390,"height":844})]:
                    context=browser.new_context(viewport=size,service_workers="block",accept_downloads=False)
                    try:
                        context.route("**/*",lambda route: route.continue_() if local_url(route.request.url,origin) and route.request.method in {"GET","HEAD"} else route.abort())
                        # Supported by modern Playwright; block WebSocket traffic completely.
                        if not hasattr(context,"route_web_socket"):
                            rows.append(report("product-audit","WARN","WEBSOCKET_INTERCEPTION_UNAVAILABLE"))
                            continue
                        context.route_web_socket("**/*",lambda ws: ws.close())
                        page=context.new_page()
                        response=page.goto(url,wait_until="domcontentloaded",timeout=20000)
                        if not response or response.status>=400 or not local_url(page.url,origin):
                            rows.append(report("product-audit","FAIL","PAGE_LOAD_FAILED")); continue
                        stats=page.evaluate("""() => { const all=[...document.querySelectorAll('button,a,input[type=button],input[type=submit],[role=button]')]; const candidates=all.filter(e=>e.matches(':disabled,[aria-disabled=true]') || (e.tagName==='A' && (!e.getAttribute('href') || e.getAttribute('href')==='#'))); return {controls:all.length,review_candidates:candidates.length}; }""")
                        # No selectors, names, route contents, screenshots, or DOM are persisted.
                        row=report("product-audit","WARN","CONTROLS_REQUIRE_HUMAN_INTERACTION_REVIEW")
                        rows.append({**row,"route_index":i,"viewport":name,"controls":stats["controls"],"review_candidates":stats["review_candidates"]})
                        if axe_file:
                            # Optional trusted local axe bundle; no remote script loads.
                            path=Path(axe_file)
                            if path.is_symlink() or not path.is_file() or path.stat().st_size>5_000_000:
                                rows.append(report("axe","FAIL","INVALID_LOCAL_BUNDLE"))
                            else:
                                page.add_script_tag(path=str(path.resolve()))
                                n=page.evaluate("async () => (await axe.run()).violations.length")
                                rows.append({**report("axe","FAIL" if n else "PASS","VIOLATION_COUNT"),"count":n})
                        else:
                            rows.append(report("axe","WARN","REVIEWED_LOCAL_AXE_BUNDLE_REQUIRED"))
                    finally: context.close()
            browser.close()
    except Exception:
        # Never echo exception text: it can include route data or developer paths.
        rows.append(report("product-audit","FAIL","AUDIT_EXECUTION_ERROR"))
    return summarize(rows)
