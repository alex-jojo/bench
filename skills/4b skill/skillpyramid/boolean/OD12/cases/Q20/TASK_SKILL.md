# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the store's options based on the order's attributes and conditional rules.

## Possible Strategies
Evaluate the order's attributes against the store's conditions in sequence. The first true condition determines the promotion. If none apply, use the default promotion.

## Retrieved Lessons
- Membership status (b) directly triggers "Double points" when true.
- App orders (c) with subtotal ≥ 200 (d) trigger "CNY 20 off".
- First-order status (a) triggers "Double points" if true.

## Execution Checklist
1. **Check if the order is a first order (a):** If true, apply "Double points".
2. **Check if the customer is a member (b):** If true, apply "Double points".
3. **Check if the order is placed via app (c):** If true, check if subtotal ≥ 200 (d). If true, apply "CNY 20 off".
4. **Check if the order includes a store-brand item (e):** If true, apply "CNY 20 off".
5. **Check if the order is on a weekend (f):** If true, apply "Free shipping".
6. **Default:** If none of the above conditions are true, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the specified order.
- Verify that each fact is used exactly once across the conditions.
- Current observations and environment feedback always override this skill.