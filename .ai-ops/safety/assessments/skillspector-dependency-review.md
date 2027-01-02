# SkillSpector dependency exposure review

State: pending_review; no activation.
Sources: https://github.com/NVIDIA/SkillSpector/blob/main/pyproject.toml and https://github.com/NVIDIA/skillspector/releases

Mutable main metadata lists version 2.14.0 and dependencies including httpx, openai, langgraph, langchain-anthropic, langchain-aws, langchain-openai, boto3, langsmith, google-auth, yara-python and tree-sitter. These are observed declarations, not a verified resolved dependency inventory. Release page describes v2.13.1 maintenance security fixes and short revision f3b2569; neither is an approved immutable pin.

Review priorities: provider and cloud credential discovery, telemetry, outbound HTTP, native wheels, parser limits, dependency integrity and license compatibility. Require exact full revision, artifact hashes, locked transitive inventory, offline vulnerability evidence and independent review. No provider credentials, no MCP extra, no external calls, no private input, R0. No installation or execution performed. Activation and release denied.
