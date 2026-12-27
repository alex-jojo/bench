# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on order conditions and facts.

## Possible Strategies
Evaluate the three conditions in order: 
1. Check if the customer is a first-order (a) or member (b). 
2. Check if the order was placed via app (c), has a subtotal of at least CNY 200 (d), and includes a store-brand item (e). 
3. Check if the order was placed on Saturday or Sunday (f). 
Use the first true condition. If none are true, apply the default "No promotion".

## Retrieved Lessons
- "Double points" applies to first-time orders or members (a OR b).
- "CNY 20 off" applies to app orders with subtotal and store-brand item (c AND d AND e).
- "Free shipping" applies to weekend orders (f).
- Default is "No promotion" if none of the conditions are met.

## Execution Checklist
1. Check if a (first order) or b (member) is true:
   - If true, select "Double points".
2. Else, check if c (app), d (subtotal ≥ 200), and e (store-brand item) are all true:
   - If true, select "CNY 20 off".
3. Else, check if f (Saturday/Sunday) is true:
   - If true, select "Free shipping".
4. Else, select "No promotion".

## Cautions
- Ensure each fact is used exactly once across conditions.
- Prioritize the first true condition in order.
- Environment feedback always overrides this skill.