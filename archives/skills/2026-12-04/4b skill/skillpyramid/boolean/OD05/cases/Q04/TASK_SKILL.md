# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the options based on the order's conditions.

## Possible Strategies
Evaluate the order against three conditions in sequence. The first true condition determines the promotion. If none are true, select the default.

## Retrieved Lessons
- **Condition Order**: Check the subtotal (d) first, then the day of the week (f), and finally if it's a first order (a).
- **Promotion Logic**: A subtotal of ≥CNY 200 (d) typically triggers "CNY 20 off". A Saturday (f) triggers "Free shipping". A first order (a) triggers "Double points".

## Execution Checklist
1. **Check Subtotal (d)**: If the merchandise subtotal is ≥CNY 200, apply "CNY 20 off".
2. **Check Day of Week (f)**: If the order is placed on Saturday or Sunday, apply "Free shipping".
3. **Check First Order (a)**: If it's the customer's first order, apply "Double points".
4. **Default**: If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (d → f → a).
- Verify that all facts are accounted for and that the order's conditions align with the promotion rules.
- Environment feedback always overrides the generated skill.