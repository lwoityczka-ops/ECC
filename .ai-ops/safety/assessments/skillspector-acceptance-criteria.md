# SkillSpector acceptance criteria

Source: https://github.com/NVIDIA/SkillSpector/releases and https://github.com/NVIDIA/SkillSpector

Candidate v2.14.0 remains inactive. Release workflow provides wheel and source distribution, not PyPI publication. Do not assume a same-version package from another channel is identical.

Required acceptance: full immutable revision and independently verified artifact digest; reviewed dependency lock and licenses; offline vulnerability snapshot with documented freshness; no provider credentials or network; synthetic fixtures only; explicit incomplete-inspection rejection including complete_with_caveats pending independent review; retain findings and coverage diagnostics; version-specific baselines; bounded execution and sanitized reports. Test benign, malicious, unsupported, timeout and missing-dependency cases. Never infer safety from a zero exit status alone.

No installation or execution performed. Owner approval and independent review outstanding. Activation and release denied. R0 additional spending.
