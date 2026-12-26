# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using provided facts (a-f) to determine the first matching promotion rule. If none match, apply the default "No promotion".

## Possible Strategies
1. Parse order facts into variables a-f
2. Evaluate conditions in fixed priority order (e.g., e, c AND d, e AND f)
3. Select first matching promotion option from allowed values
4. Apply default if all conditions fail

## Retrieved Lessons
- **OD-od11-h09**: Free shipping requires app-order (c) AND subtotal ≥200 (d)
- **OD-od11-h05**: CNY 20 off applies when store-brand item (e) is true
- **promotion-condition-evaluation**: Evaluate facts in fixed order with priority

## Execution Checklist
1. Map input to facts:
   - a: false (prior orders = 2)
   - b: false (membership = "Regular customer")
   - c: true (order_channel = "App")
   - d: false (subtotal = 86 < 200)
   - e: true (product_brands includes store-brand)
   - f: false (order_day = Wednesday)

2. Evaluate conditions in order:
   - **Condition 1**: e (store-brand item) → true
   - **Condition 2**: c AND d (app + subtotal ≥200) → false (d is false)
   - **Condition 3**: e AND f (store-brand + weekend) → false (f is false)

3. Apply first true condition:
   - Condition 1 (e) triggers "CNY 20 off" per OD-od11-h05

4. If all conditions false, apply default "No promotion"

## Cautions
- Strictly follow condition evaluation order
- Membership status "Regular customer" explicitly negates membership-based conditions
- Default applies only when all conditions fail
- Ensure each of the six facts is used exactly once across conditions

Current observations and environment feedback always override this skill.