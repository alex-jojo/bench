# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the order's attributes by evaluating conditions in a fixed priority sequence.

## Possible Strategies
1. Check if the merchandise subtotal meets the minimum threshold (CNY 200) first.
2. If not, check for store-brand items.
3. If not, check if the order was placed on a weekend.
4. If not, check if it's a first order.
5. If not, check membership status.
6. If not, check if the order was placed through the app.
7. Apply the corresponding promotion for the first true condition.
8. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **od-od02-h09**: "Double points" requires both app channel (c) and subtotal ≥ CNY 200 (d) to be true.
- **od-od02-h12**: "Free shipping" applies if weekend (f) is the first true condition and higher-priority conditions (d/e) are false.
- **condition-evaluation-order**: Conditions must be evaluated in strict priority order: d > e > f > a > b > c.

## Execution Checklist
1. **Verify d (subtotal ≥ CNY 200)**: True (218 CNY)
2. **Check if c (app channel) is true**: False (Website)
3. **Since d is true but c is false, "Double points" does not apply**
4. **Check e (store-brand item)**: False (Third-party brands only)
5. **Check f (weekend)**: True (Saturday), but d was already true
6. **Apply promotion for first true condition (d)**: "CNY 20 off" (as per d's priority and criteria)
7. **Final Promotion**: "CNY 20 off"

## Cautions
- Ensure conditions are evaluated in strict priority order (d > e > f > a > b > c).
- "Double points" requires both d and c to be true.
- "Free shipping" only applies if f is the first true condition and d/e are false.
- Defaults to "No promotion" only when all conditions are false.