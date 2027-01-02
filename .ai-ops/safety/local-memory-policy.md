# Team 5 — local memory

Use ECC/.ai-ops-memory/ only after verifying gitignore, restricted filesystem permissions and local-only storage. Never persist raw career transcripts, child data, credentials or PII. Default to no persistence when classification or redaction is uncertain. Store minimal sanitized summaries, not raw logs. Do not transmit memory to external endpoints.

Claude-Mem and Obsidian Skills are candidates for local session summaries and vault notes. Headroom and Context Mode are candidates for bounded local processing of large logs, evaluations and shot manifests. Caveman remains disabled by default; only non-sensitive boilerplate summaries may be considered after review. No tool activation before immutable pin, licence, dependency review, scan and explicit approval. Compression is not redaction. Verify telemetry disabled, retention and deletion behavior, and no Git tracking using synthetic fixtures before activation.
