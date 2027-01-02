# SkillSpector source verification

Source: https://github.com/NVIDIA/SkillSpector/commit/507556b
Release PR: https://github.com/NVIDIA/SkillSpector/pull/1410

Observed release merge for v2.14.0 includes uv.lock, pyproject.toml, public release regression scripts and distribution tests. Lockfile presence is verified, not its contents or integrity. Full immutable SHA and artifact digest remain outstanding. Upstream regression results are not ECC test results.

Require release-specific lockfile review, credential-free offline execution and independent review before owner test approval. No installation or activation. R0 additional expenditure.
