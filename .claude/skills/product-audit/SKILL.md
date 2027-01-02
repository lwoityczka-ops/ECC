---
name: product-audit
description: Evidence-driven desktop and mobile product usability and accessibility audit on synthetic local fixtures.
---
# Product Designer Gate

1. Obtain the owner's authorised route list, a synthetic fixture, and a disposable loopback environment. Never connect to a production or third-party site; never use client records, career interviews, children, actual purchases, or real payments.
2. Open every primary route at 1440×900 and 390×844 (also test keyboard focus and 200% zoom). Use Playwright; consider reviewed Obscura only for an unavailable rendering capability, never to evade a denial. Block non-loopback traffic, forms, and WebSocket requests.
3. Identify candidate dead controls (missing href, disabled navigation, unreachable controls); manually exercise intended safe synthetic actions with the owner-approved test plan. Count working, broken, and not-tested controls separately. An enabled button alone is not success. Take local synthetic-only screenshots in a protected scratch directory; never put screenshots/DOM/labels with personal data into reports or artifacts.
4. Run a reviewed local axe-core bundle and record counts and manual WCAG 2.2 AA evidence. Missing browser, axe, route, or functional interaction proof is a review hold, never PASS. Verify motion-reduction, keyboard operation, error handling and clarity.
5. Produce one structured row per finding: Screen (synthetic route index), Kind, Severity (BLOCKER/WARN/INFO), evidence (sanitised), Broken/Blocker requests, What is great, and Fix list. State "Stays: ..." and "Done when: ..." per fix. Use paste-ready "Part 1 of N: biggest problems" ordered by severity.
6. Give only aggregate counts in shared traces. Independent reviewer confirms findings, then owner approves remediation. Do not automatically click destructive/financial controls, alter app source, or publish.
