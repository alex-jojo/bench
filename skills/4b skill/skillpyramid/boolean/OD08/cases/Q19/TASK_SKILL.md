# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on the order's attributes and the store's rules.

## Possible Strategies
1. Check if the order includes a store-brand item (e). If true, apply "Double points".
2. Check if the customer is a member (b) and the subtotal is at least CNY 200 (d). If both are true, apply "Double points".
3. Check if the order is a first order (a) and placed through the app (c). If both are true, apply "Double points".
4. If none of the above conditions are met, check if the order was placed on Saturday or Sunday (f). If true, apply "Free shipping".
5. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- "apply-double-points-based-on-conditions": Applies "Double points" when any of the three conditions (store-brand item, member+subtotal, first-order+app) are met.
- "OD-od08-h07": Applies "Free shipping" when the order is placed on Saturday, with priority to "Double points" conditions first.
- "OD-od08-h18": Applies "CNY 20 off" based on order day, with reuse of "Double points" logic for condition checks.
- "OD-od08-h05": Applies "CNY 20 off" when the order was placed via the app, with reuse of the double points logic for condition evaluation.

## Execution Checklist
- Check if the order includes a store-brand item (e). If true, apply "Double points".
- If not, check if the customer is a member (b) and the subtotal is at least CNY 200 (d). If both are true, apply "Double points".
- If not, check if the order is a first order (a) and placed through the app (c). If both are true, apply "Double points".
- If none of the above, check if the order was placed on Saturday or Sunday (f). If true, apply "Free shipping".
- If none of the conditions are met, apply "No promotion".

## Cautions
- Ensure that the conditions are checked in the specified order to prioritize the correct promotion.
- If multiple conditions are true, the first true condition in the order takes precedence.
- Always verify the order's attributes against the store's rules to avoid misapplication of promotions.