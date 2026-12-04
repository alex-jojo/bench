# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on hierarchical conditions involving directory structure, file type, and priority rules.

## Possible Strategies
Evaluate path components against ordered conditions:
1. Check if the immediate subdirectory under `sdk/src/` or `sdk/tests/` is `payments` (highest priority)
2. Check for `generated`, `v2`, or `models` directories combined with `.py` files
3. Check if path starts with `sdk/tests/`
4. Default to `@example/core`

## Retrieved Lessons
- "path-to-team-assignment-rules" provides the structured approach to evaluate path components against ownership conditions, emphasizing strict evaluation order and priority rules.

## Execution Checklist
1. Split the file path into components: `sdk/src/payments/v1/generated/codecs/refund_codec.py`
2. Check condition a: The directory immediately after `sdk/src/` is `payments` → **True**
3. Since condition a is satisfied, assign to `@example/payments` regardless of other conditions
4. Verify no higher-priority conditions override this decision

## Cautions
- Always evaluate conditions in strict order (a > b > c/d/e > default)
- `@example/payments` takes precedence over all other conditions
- `generated`, `v2`, or `models` directories combined with `.py` files only apply when condition a is not met

Current observations and environment feedback always override this skill.