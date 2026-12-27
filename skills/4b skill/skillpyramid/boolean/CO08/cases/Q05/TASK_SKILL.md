# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename rules, prioritizing conditions as defined by the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path contains a `v2` directory component (condition d).
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
3. If neither, check for other directory components (generated, models) or filename suffix (.py).
4. Apply the first matching condition's team assignment.

## Retrieved Lessons
- **CO-co08-h01**: `v2` directories always take precedence over other conditions, assigning the team to `@example/core`.
- **CO-co08-h13**: `payments` directory after `sdk/src/` or `sdk/tests/` assigns the team to `@example/payments`.
- **CO-co08-h18**: Conditions are evaluated in strict order (a > b > c > d > e > f), with `v2` overriding other conditions.

## Execution Checklist
- **Check for `v2` directory**: The path `sdk/src/payments/v2/generated/models/refund.py` contains `v2`, so condition d is true.
- **Apply condition d**: Since `v2` is present and takes precedence, the team is `@example/core`.
- **Verify no conflicting conditions**: No earlier conditions (a, b, c, e, f) override `v2` in this path.

## Cautions
- `v2` directories always override other conditions, even if `payments` is present in the path.
- Ensure the `v2` directory is not a filename but a directory component in the path.
- Filename checks (.py) only apply if no directory conditions are met.

Current observations and environment feedback always override this skill.