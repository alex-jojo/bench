# Promotion Assignment Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's conditions.

## Possible Strategies
1. Check if the order is a first order (a) and the customer is a member (b). If true, apply "Double points".
2. Else, check if the order was placed via app (c) and on Saturday (f). If true, apply "CNY 20 off".
3. Else, check if the subtotal is ≥ CNY 200 (d) and the order includes a store-brand item (e). If true, apply "Free shipping".
4. Else, apply "No promotion".

## Retrieved Lessons
- "OD-od08-h18": Saturday orders trigger "CNY 20 off" promotion.
- "OD-od08-h03": Subtotal ≥200 and non-app orders trigger "Free shipping".
- "OD-od08-h07": Saturday/Sunday orders trigger "Free shipping".

## Execution Checklist
- Check if `a` (first order) and `b` (member) are true. If yes, select "Double points".
- Else, check if `c` (app) and `f` (Saturday) are true. If yes, select "CNY 20 off".
- Else, check if `d` (subtotal ≥200) and `e` (store-brand item) are true. If yes, select "Free shipping".
- Else, select "No promotion".

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are evaluated exactly once across conditions.
- Prioritize condition order as specified in the task structure.
- Environment feedback always overrides this logic.