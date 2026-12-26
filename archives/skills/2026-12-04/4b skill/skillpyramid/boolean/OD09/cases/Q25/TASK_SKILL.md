# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied by the store based on order conditions and facts.

## Possible Strategies
1. Check if the first condition (a, b, or c) is true. If so, apply the promotion associated with that condition.
2. If the first condition is false, check the second condition (d, e, or f). If true, apply the promotion associated with that condition.
3. If the second condition is false, check the third condition. If true, apply the promotion associated with that condition.
4. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- "Double points" applies when order is via app (c) and includes store-brand item (e).
- "CNY 20 off" applies when customer is a member (b) and includes store-brand item (e).
- "Double points" applies when subtotal is at least CNY 200 (d), unless another condition is true first.
- "CNY 20 off" applies when subtotal is at least CNY 200 (d) and includes store-brand item (e).

## Execution Checklist
1. Check if the customer is a first order (a): false (prior orders = 2).
2. Check if the customer is a member (b): false (Regular customer).
3. Check if the order is via app (c): false (Website).
4. Check if subtotal is at least CNY 200 (d): true (218).
5. Check if order includes store-brand item (e): true.
6. Check if order is on Saturday/Sunday (f): false (Wednesday).

Since the first condition (a, b, c) is false, check the second condition (d, e, f). The second condition is true because d is true. Apply "CNY 20 off" as the promotion.

## Cautions
- Ensure all conditions are evaluated in order.
- Verify that the correct promotion is applied based on the first true condition.
- The default "No promotion" is used only if all conditions are false.