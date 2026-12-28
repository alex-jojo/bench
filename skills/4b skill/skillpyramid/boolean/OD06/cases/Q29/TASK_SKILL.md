# Determine Promotion Based on Order Details

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes.

## Possible Strategies
Evaluate the order's attributes against predefined conditions in sequence. The first true condition dictates the promotion. If none apply, default to "No promotion".

## Retrieved Lessons
- If a customer is a first-time user (a) and placed the order via the app (c), the promotion is "Double points".
- If the order is placed on Saturday (f), the promotion is "Free shipping".
- If the customer is a member (b) and has a subtotal ≥ CNY 200 (d), the promotion is "Double points".
- If all conditions are false, the default is "No promotion".

## Execution Checklist
1. Check if the customer is a first-time user (a = true) and has a subtotal ≥ CNY 200 (d = true). If true, apply "Double points".
2. If the first condition is false, check if the order includes a store-brand item (e = true) and was placed on Saturday/Sunday (f = true). If true, apply "Free shipping".
3. If the second condition is false, check if the order was placed via the app (c = true) and the customer is a member (b = true). If true, apply "Double points".
4. If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Conflicting facts (e.g., membership status) must be resolved based on the order's actual attributes.
- The order's day of the week (f) and membership status (b) may influence different conditions but are not prioritized over others.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.