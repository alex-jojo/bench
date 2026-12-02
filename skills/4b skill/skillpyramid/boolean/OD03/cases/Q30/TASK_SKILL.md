# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on specific conditions involving membership status, order channel, subtotal, store-brand items, and order day.

## Possible Strategies
1. Check if the customer is a member (b) and placed the order via the app (c) → "CNY 20 off".
2. If the above condition is false, check if the order includes a store-brand item (e) and was placed on Saturday/Sunday (f) → "Free shipping".
3. If the above conditions are false, check if the order is a first order (a), placed via the app (c), and includes a store-brand item (e) → "Double points".
4. If none of the conditions are met, apply the default "No promotion".

## Retrieved Lessons
- **OD-od03-h12**: Applies "CNY 20 off" when the customer is a member (b) and the order is placed via the app (c).
- **OD-od03-h15**: Applies "Free shipping" when the order includes a store-brand item (e) and is placed on Saturday/Sunday (f).
- **OD-od03-h16**: Applies "Double points" when the order is a first order (a), placed via the app (c), and includes a store-brand item (e).

## Execution Checklist
- **Check membership status (b)** and **order channel (c)**: If both are true, apply "CNY 20 off".
- **If the above fails**, check if the order includes a store-brand item (e) and was placed on Saturday/Sunday (f): If both are true, apply "Free shipping".
- **If the above fails**, check if the order is a first order (a), placed via the app (c), and includes a store-brand item (e): If all are true, apply "Double points".
- **If none of the conditions are met**, apply the default "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order. Facts must be used exactly once across conditions.
- The default "No promotion" is only applied when all conditions are false.
- Verify that the order's facts align with the conditions being checked.