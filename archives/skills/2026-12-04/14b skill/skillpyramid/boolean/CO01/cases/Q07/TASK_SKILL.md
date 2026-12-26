# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file based on its path in a codebase using ordered hierarchical conditions.

## Possible Strategies
Evaluate path components against ordered conditions: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If neither, check for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- From `ordered-hierarchical-path-team-assignment`: Conditions are evaluated in strict order, with earlier conditions overriding later ones.
- From `hierarchical-path-team-assignment`: Condition a (payments directory) takes precedence over test directories and generated/v2/models directories.
- From `CO-co01-h02`: While generated/v2/models directories can override other conditions, they only apply when condition a is not met.

## Execution Checklist
1. Split the file path into components: `sdk/src/payments/v2/generated/models/refund.py` → `["sdk", "src", "payments", "v2", "generated", "models", "refund.py"]`
2. Check condition a: Is the directory immediately after `sdk/src/` exactly `payments`? Yes → Assign `@example/payments`
3. If condition a were false, check condition b: Does the path start with `sdk/tests/`? No
4. If condition b were false, check for any directory component containing `generated`, `v2`, or `models`? Yes (multiple matches), but condition a already took precedence
5. If none of the above, default to `@example/core`

## Cautions
- Always evaluate conditions in strict order: a → b → c/d/e → default
- Condition a overrides all other conditions when true
- Generated/v2/models directories only apply when condition a is false
- File extensions (e.g., `.py`) are not explicitly evaluated unless part of condition a

Current observations and environment feedback always override this skill.