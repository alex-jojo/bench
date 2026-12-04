# Path-to-Team Mapping for Code Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path using a strict priority hierarchy, focusing on `sdk/src/payments/` and `sdk/tests/payments/` directories.

## Possible Strategies
Evaluate file paths against priority-based conditions:
1. Direct match for `sdk/src/payments/` or `sdk/tests/payments/` (highest priority)
2. Check for `sdk/tests/` prefix with `generated`, `v2`, or `models` directories and `.py` files
3. Check for `generated`, `v2`, or `models` directories at any depth
4. Default to `@example/quality`

## Retrieved Lessons
- **CO-co11-h04**: Paths starting with `sdk/src/payments` or `sdk/tests/payments` are directly assigned to `@example/payments` without further checks.
- **priority-based-path-to-team-mapping**: Condition a (payments directory immediately after `sdk/src/` or `sdk/tests/`) takes precedence over all other conditions.
- **CO-co11-h19**: Non-payments paths in `sdk/src/` default to `@example/quality` if no other conditions apply.

## Execution Checklist
1. **Check condition a**: Split the path on `/`. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments` and stop evaluation.
   - For `sdk/src/payments/v1/custom/codecs/refund_codec.py`, this condition is satisfied.
2. **If condition a is false**, check if the path starts with `sdk/tests/` (condition b). If true, look for `generated`, `v2`, or `models` directories (conditions c/d/e) and a `.py` filename (condition f).
3. **If condition b is false**, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e). Assign to `@example/core` if found.
4. **Default**: Assign to `@example/quality`.

## Cautions
- Later directory names like `payments` do not override initial directory matches.
- `generated`, `v2`, or `models` directories at any depth trigger different team assignments only if condition a is false.
- File extensions like `.py` are not directly used in team assignment rules unless under condition b.

Current observations and environment feedback always override this skill.