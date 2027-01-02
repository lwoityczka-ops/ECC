# Team 4 — research routing

Reconcile with .ai-ops/research/browser_router.py on chore/master-stack-2027-01 before modifying runtime routing. Preserve its public URL, DNS, redirect, robots and terms checks and STOP on 401/403/407/429/451, CAPTCHA and explicit denial.

- Playwright: default local/CI UI tests in isolated synthetic environment.
- Chrome DevTools: approved live DOM/console inspection; never capture credentials or private customer data.
- Context7: version-specific public library documentation; send only public package/version identifiers, no private code.
- Agent Reach and last30days: authorized public trend research only, no private scraping.
- Obscura: rendering incompatibility fallback only on otherwise authorized public pages; never bypass access denial.

No raw fetched content, URLs with secrets, DOM dumps or console logs in persistent logs. Emit only allowlisted route, outcome and aggregate counts. Redact any retained research excerpts before storage. All candidates remain inactive pending source pinning, scanning, approval and runtime enforcement tests. No paid calls without ledger approval.
