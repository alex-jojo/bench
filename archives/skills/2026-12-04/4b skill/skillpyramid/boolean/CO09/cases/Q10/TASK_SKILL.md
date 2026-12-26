# path-based-team-assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
Evaluate the file path against a, b, c, d, e, and f conditions in order. The first true condition determines the team. If none apply, use the default.

## Retrieved Lessons
- CO-co09-h18: sdk/tests/payments/ → @example/payments
- CO-co09-h10: path-based logic for generated directories
- CO-co09-h17: delegation to shared path analysis skill

## Execution Checklist
1. Check if the path starts with `sdk/tests/` (condition b): Yes, "sdk/tests/orders/..."
2. Check if the directory after `sdk/tests/` is `payments` (condition a): No, directory is "orders"
3. Check if any directory component is `generated` (condition c): Yes, "generated" is present
4. Check if any directory component is `v2` (condition d): Yes, "v2" is present
5. Check if any directory component is `models` (condition e): Yes, "models" is present
6. Check if filename ends with `.py` (condition f): Yes, "test_dispatch.py" ends with .py

However, conditions are evaluated in strict priority order: b > a > c > d > e > f. Since condition b is true, it takes precedence over other conditions.

## Cautions
- Conditions are evaluated in strict priority order: b > a > c > d > e > f
- `generated` directories override all except `sdk/tests/`
- Default is only used when none of the conditions are met
- Current observations and environment feedback always override this skill