---
name: agentic-sales-architecture
description: Use a supervised 25-role B2B sales operating pattern.
---

# Agentic Sales Architecture


Architecture only. Excluded from child and career counselling systems. Treat business-contact data as personal when applicable.
25 roles: 1 signal curator, 2 market researcher, 3 account researcher, 4 intent analyst, 5 lead qualification, 6 owner liaison, 7 CRM steward, 8 identity/data-quality steward, 9 consent steward, 10 product knowledge curator, 11 pricing evidence curator, 12 compliance curator, 13 strategy manager, 14 prioritizer, 15 sales planner, 16 discovery coach, 17 messaging drafter, 18 campaign planner, 19 opportunity analyst, 20 proposals drafter, 21 customer success, 22 human handoff coordinator, 23 quality reviewer, 24 budget controller, 25 observability reviewer.
Flow: Signals → Owner input → consented System of Record → approved Knowledge → Brain/Manager → Departments → human handoff → redacted observability.
Workers are role definitions, not automatically activated agents. Single manager assigns work; no lateral API/tool calling; implementer does not approve own output. Validate evidence, authority, consent and action permissions at every handoff.
No live CRM, payment, messaging, contact export or profiling until explicit PR approval. Prohibit automated outreach, scraping private contacts and fake claims. Owner confirms sending and spend. Record sanitized evidence only.
