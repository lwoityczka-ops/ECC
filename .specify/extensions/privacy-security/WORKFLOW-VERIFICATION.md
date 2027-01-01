# Security workflow verification

- Record repository, deployment commit, workflow name, run ID and triggering event.
- Prefer direct run-ID lookup when supported. Otherwise query both push and pull_request events, or an unfiltered commit lookup if supported.
- An empty event-filtered result is not proof that a workflow is missing or failed.
- A screenshot may establish the displayed status at capture time, but does not establish the current API status.
- Deduplicate by run ID. Do not substitute a different commit or workflow for the targeted run without recording the distinction.
- Classify queued, in-progress, unavailable, skipped, cancelled and successful runs separately. Only a confirmed successful conclusion counts as a workflow pass.
- Investigate persistent queue delays using read-only runner, approval and billing information where available. Do not cancel, rerun or modify settings without separate authorization.
- Report sanitized counts, run links and evidence limitations. Never disclose raw secret matches.
- A successful workflow is not proof that the repository is free of every vulnerability. Verify applicable scan steps and coverage before production approval.
