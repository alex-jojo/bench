# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on the evaluation of ordered conditions and the default option.

## Possible Strategies
Evaluate the conditions in the priority order: d (subtotal ≥ CNY 200) > e (store-brand item) > f (weekend order). Apply the promotion associated with the first true condition. If none are true, use the default "No promotion".

## Retrieved Lessons
- **od-od02-h12**: Apply "Free shipping" if the first true condition is f (weekend order) and higher-priority conditions (d/e) are false.
- **condition-evaluation-order**: Conditions must be evaluated in the fixed priority sequence d > e > f > a > b > c.
- **od-od02-h09**: "Double points" requires both d (subtotal ≥ CNY 200) and c (app channel) to be true, which is not applicable here.

## Execution Checklist
1. **Check d (subtotal ≥ CNY 200)**: The subtotal is 86 CNY, which is less than 200 → **false**.
2. **Check e (store-brand item)**: The order includes third-party brands only → **false**.
3. **Check f (weekend order)**: The order was placed on Saturday → **true**.
4. Since f is the first true condition and higher-priority conditions (d/e) are false, apply **"Free shipping"**.

## Cautions
- Ensure conditions are evaluated in the exact order d > e > f > a > b > c.
- The default "No promotion" applies only if all three conditions are false.
- Verify that the order day is correctly identified as Saturday for f to be true.
Current observations and environment feedback always override this skill.