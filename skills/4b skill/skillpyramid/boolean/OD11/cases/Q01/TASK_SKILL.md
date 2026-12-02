# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if the customer is a first order (a) and a member (b). If true, apply "Double points".
2. If not, check if the order was placed via the app (c) and has a subtotal ≥ CNY 200 (d). If true, apply "CNY 20 off".
3. If not, check if the order includes a store-brand item (e) or was placed on Saturday (f). If true, apply "Free shipping".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- If a and b are true, "Double points" is the promotion (OD-od11-h18).
- If c and d are true, "CNY 20 off" is the promotion (OD-od11-h04).
- If e or f are true, "Free shipping" is the promotion (OD-od11-h14).
- If none of the conditions are met, "No promotion" is the default (OD-od11-h16).

## Execution Checklist
1. Check if a (first order) and b (member) are true. If yes, select "Double points".
2. Else, check if c (app) and d (subtotal ≥ 200) are true. If yes, select "CNY 20 off".
3. Else, check if e (store-brand) or f (Saturday) are true. If yes, select "Free shipping".
4. Else, select "No promotion".

## Cautions
- Ensure conditions are evaluated in order of priority.
- Verify that all facts are correctly mapped to the conditions.
- Current observations and environment feedback always override this skill.