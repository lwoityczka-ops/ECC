---
name: speckit-parallel
description: Orchestrate parallel Spec Kit implementation waves with worktree isolation and merge barriers.
---

# Spec Kit Parallel Execution

## When to use
Use when tasks.md contains multiple independent [P] tasks that touch disjoint files.

## Rules
1. Run sdd-parallel wave planning before delegating any [P] task to a sub-agent.
2. Never assign two agents to tasks whose AST or call graph overlaps.
3. Each agent works only in its assigned track slot. Out-of-scope writes are blocked at the hook level.
4. Merge a wave only after its quality gate passes; do not merge mid-wave.

## Verified CLI and governance
- The requested .specify/parallel.config.yml is an ECC policy declaration; sdd-parallel 0.2.5 does not directly load it. Its native configuration is [tool.sdd-parallel] in pyproject.toml or .parallel-config.json.
- Plan with `sdd-parallel plan --kit spec-kit --max-tracks 3 --dry-run`. Review all task footprints, dependency edges and AST findings before creating worktrees. If call-graph evidence is missing or ambiguous, run serially.
- Use the default fixed track slots; never use dynamic worktrees or more than three tracks. Do not enable autopilot or live inference.
- Verify the write guard is installed and enforceable for the selected agent harness, including a denied out-of-scope write test; an advisory hook is not a security sandbox. If verification fails, stop parallel work.
- Run `sdd-parallel verify-wave --kit spec-kit --max-tracks 3 --wave N` and obtain an independent quality review. Do not skip gates or defer violations to bypass review.
- Only with explicit owner approval, on an isolated integration branch, use `sdd-parallel merge --kit spec-kit --max-tracks 3 --wave N --strict-gates --no-partial-merge`. Never automatically merge to main.
- Keep security-governance checks and MCP deny rules in force. Use no paid services without approval.
