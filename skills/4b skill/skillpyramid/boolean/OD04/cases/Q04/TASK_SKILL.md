# Determine Promotion Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes.

## Possible Strategies
1. Check if the order includes a store-brand item (e) and was placed on Saturday (f). If both are true, apply "Free shipping".
2. Else, check if the subtotal is at least CNY 200 (d) and the customer is a member (b). If both are true, apply "CNY 20 off".
3. Else, check if the order is a first order (a) and placed through the app (c). If both are true, apply "Double points".
4. Else, select "No promotion".

## Retrieved Lessons
- "Free shipping" applies when e (store-brand item) and f (Saturday) are true (OD-od04-h07, OD-od04-h11).
- "CNY 20 off" applies when d (subtotal ≥ 200) and b (member) are true (OD-od04-h20).
- "Double points" applies when a (first order) and c (app) are true (OD-od04-h12).

## Execution Checklist
1. Check if the order includes a store-brand item (e) and was placed on Saturday (f). If both are true, select "Free shipping".
2. Else, check if the subtotal is at least CNY 200 (d) and the customer is a member (b). If both are true, select "CNY 20 off".
3. Else, check if the order is a first order (a) and placed through the app (c). If both are true, select "Double points".
4. Else, select "No promotion".

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Current observations and environment feedback always override this skill.