# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions and prioritization rules.

## Possible Strategies
1. Check if the path meets condition a (payments directory immediately after sdk/src/ or sdk/tests/)
2. Check if the path meets condition b (starts with sdk/tests/)
3. Check if any directory component matches generated, v2, or models
4. Use the default team if none of the above conditions apply

## Retrieved Lessons
- Conditions must be evaluated in strict order: a → b → c/d/e → default.
- No overlapping conditions are allowed; each path satisfies exactly one condition.
- Filename extensions (e.g., `.py`) are irrelevant unless part of conditions c/d/e.

## Execution Checklist
- **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  For `sdk/src/orders/v1/generated/models/dispatch.py`, this is **false**.
- **Check Condition b**: Does the path start with `sdk/tests/`?  
  For `sdk/src/orders/v1/generated/models/dispatch.py`, this is **false**.
- **Check Conditions c/d/e**: Is any directory component exactly `generated`, `v2`, or `models`?  
  The path includes `generated` and `models` → **true**.
- **Assign Team**: Use `@example/sdk-tooling` for paths matching c/d/e.

## Cautions
- Conditions must be evaluated in order. The default team is used only if all conditions are false.
- Ensure directory components are checked at any depth (e.g., `generated` in `sdk/src/orders/v1/generated/models/`).

Current observations and environment feedback always override this skill.