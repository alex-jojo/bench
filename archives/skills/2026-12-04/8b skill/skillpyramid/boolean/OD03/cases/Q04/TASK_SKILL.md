# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order details by evaluating conditions in order and applying the first true condition's promotion.

## Possible Strategies
1. Check if the order is the customer's first order (a).
2. Check if the order was placed via app (c).
3. Check if the subtotal meets the threshold (d).
4. If none of the conditions are true, default to "No promotion".

## Retrieved Lessons
- **OD-od03-h05**: If the order is the customer's first order (a), the promotion is "Double points".
- **OD-od03-h13**: If the order includes a store-brand item (e) and meets the subtotal threshold (d), the promotion is "CNY 20 off".
- **OD-od03-h20**: If the subtotal meets the threshold (d) and is the first true condition, the promotion is "CNY 20 off".

## Execution Checklist
- **Check a (first order)**: If true, apply "Double points".
- **Check c (placed via app)**: If true, check if it's the first true condition.
- **Check d (subtotal ≥ CNY 200)**: If true, apply "CNY 20 off".
- **Check e (store-brand item)**: If true, check if it's the first true condition.
- **Check f (Saturday)**: If true, check if it's the first true condition.
- If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in the correct order. Incorrect order may lead to wrong promotion selection.
- The presence of multiple true conditions does not override the first true condition.
- Feedback invalidating a label confirms it is not the correct promotion but does not confirm the exact condition order.

Current observations and environment feedback always override this skill.