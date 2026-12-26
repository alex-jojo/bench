# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files in `sdk/src` or `sdk/tests` using prioritized directory and file attribute checks.

## Possible Strategies
Evaluate path components against ordered conditions: (1) Check for `payments` directory immediately after `sdk/src/` or `sdk/tests/`, (2) Check if path starts with `sdk/tests/`, (3) Check for `generated`/`v2`/`models` directories and `.py` extension.

## Retrieved Lessons
- CO-co05-h18: Hierarchical path evaluation for generated/v2/models + .py files
- CO-co05-h03: Test files with generated/v2/models directories use shared evaluation
- CO-co05-h09: Test paths with generated/v2 directories trigger team assignment

## Execution Checklist
1. **Check for payments directory**: Split path on `/` and verify if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, assign `@example/payments`.
2. **Check for test path**: If path starts with `sdk/tests/`, assign `@example/quality` (unless a higher-priority condition is met).
3. **Check for generated/v2/models and .py**: If any directory component is `generated`, `v2`, or `models` at any depth AND filename ends with `.py`, assign `@example/sdk-tooling`.

## Cautions
- Path evaluation depends on exact directory structure and file extension; avoid assuming condition order if unspecified.
- Ensure generated/v2/models directories are checked only after confirming no higher-priority conditions (like `payments` or `sdk/tests/`) apply.

Current observations and environment feedback always override this skill.