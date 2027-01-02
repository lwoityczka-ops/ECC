# Scanner isolation acceptance checklist

Source: https://github.com/NVIDIA/SkillSpector/commit/507556b

All items outstanding until independently verified:
- Disposable worker without host credentials, home directory mounts or provider tokens.
- Network denied; no remote MCP or semantic provider.
- Read-only input and separate bounded output directory; reject output aliases to inputs.
- Treat skipped, unsupported or timed-out inspection as incomplete.
- Sanitize untrusted report text and never execute report instructions.
- Regenerate and review baselines for every scanner revision.
- Enforce CPU, memory, output and wall-clock limits.
- Synthetic fixtures only; no private data; R0 additional spending.

Documentation only. No runtime enforcement, installation, activation or release approval. Full immutable revision and artifact digest remain outstanding.
