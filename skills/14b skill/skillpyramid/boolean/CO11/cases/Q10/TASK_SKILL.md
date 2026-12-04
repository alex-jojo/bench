# Path-to-Team Mapping for SDK Tests

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths starting with `sdk/tests/` to the correct CODEOWNERS team using a strict priority hierarchy.

## Possible Strategies
Evaluate path components in priority order:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. For paths starting with `sdk/tests/` (condition b), check if any directory contains `generated`, `v2`, or `models` AND filename ends with `.py` (conditions c/d/e + f)
3. If no higher conditions match, default to `@example/quality`

## Retrieved Lessons
- **CO-co11-h05**: `sdk/tests/` paths must use shared priority-based hierarchy, not hardcoded rules
- **priority-based-path-to-team-mapping**: Higher priority conditions (a > b > c/d/e > f) must override lower ones
- **CO-co11-h16**: Test paths require consistent evaluation of generated/models/v2 directories at any depth

## Execution Checklist
1. Split path on `/` and identify filename (`test_dispatch.py`)
2. Check if path starts with `sdk/tests/` (true)
3. Search all directory components for `generated`, `v2`, or `models` (found in `v2`, `generated`, `models`)
4. Confirm filename ends with `.py` (true)
5. Apply priority-based rule: `sdk/tests/` + generated/v2/models + .py → `@example/sdk-tooling`

## Cautions
- Never assume team ownership based on filename content alone
- Ensure generated/models/v2 checks occur at any directory depth
- Maintain strict evaluation order: a → b → c/d/e → f
- Do not use `@example/core` as a default for `sdk/tests/` paths

Current observations and environment feedback always override this skill.