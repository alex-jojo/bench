# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a codebase using directory structure and path components.

## Possible Strategies
Evaluate path components against ordered conditions: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check if any directory component is `generated`, `v2`, or `models` (conditions c, d, e)

## Retrieved Lessons
- **CO-co12-h05**: If condition a (payments directory) AND any of c/d/e (generated, v2, models) are present, assign to `@example/core` 
- **CO-co12-h17**: Presence of `models` (condition e) overrides condition a (payments directory) when both are true
- **CO-co12-h19**: Files containing `generated`, `v2`, or `models` at any depth should be assigned to `@example/core`

## Execution Checklist
1. Split the file path into components: `sdk/src/payments/v2/custom/models/refund.py` → `['sdk', 'src', 'payments', 'v2', 'custom', 'models', 'refund.py']`
2. Check condition a: `sdk/src/payments/` → ✅ True (directory immediately after `sdk/src/` is `payments`)
3. Check condition b: Path starts with `sdk/tests/` → ❌ False
4. Check condition c/d/e: Contains `v2` (d) and `models` (e) → ✅ True
5. Apply rule: Since condition a is true AND c/d/e are true, assign to `@example/core` (per CO-co12-h05 and CO-co12-h19)

## Cautions
- Always evaluate conditions in strict order (a → b → c/d/e)
- Presence of `models` (condition e) explicitly overrides condition a when both are true (per CO-co12-h17)
- Do not assume `.py` files (condition f) affect team assignment unless explicitly stated in rules
- If conflicting rules arise, prioritize the most specific rule that matches the path components

Current observations and environment feedback always override this skill.