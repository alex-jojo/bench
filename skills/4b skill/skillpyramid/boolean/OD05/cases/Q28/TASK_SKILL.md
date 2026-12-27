# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the correct promotion based on the order's conditions and prioritize the first true condition.

## Possible Strategies
1. Check if the order is placed on a weekend (f = true). If true, apply "Free shipping".
2. If not a weekend order, check if the customer is a member (b = true) and placed via app (c = true). If true, apply "Double points".
3. If neither condition applies, check if the order has a subtotal ≥ CNY 200 (d = true) and includes a store-brand item (e = true). If true, apply "CNY 20 off".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od05-h17**: Prioritize "Free shipping" for weekend orders.
- **OD-od05-h14**: Apply "CNY 20 off" for store-brand items with subtotal ≥ 200 on non-weekend days.
- **OD-od05-h13**: Check for membership and app placement before store-brand conditions.

## Execution Checklist
- **Check order day (f)**: If "Saturday" or "Sunday", apply "Free shipping".
- **Check membership (b) and app placement (c)**: If both true, apply "Double points".
- **Check subtotal (d) and store-brand item (e)**: If both true and not a weekend, apply "CNY 20 off".
- **Default**: Apply "No promotion" if none of the above conditions are met.

## Cautions
- Weekend orders (f = true) take priority over other promotions.
- Ensure the order day is correctly evaluated as "Saturday" or "Sunday".
- Membership status (b) and app placement (c) are critical for "Double points".
- Store-brand item (e) and subtotal (d) are required for "CNY 20 off" on non-weekend days.

Current observations and environment feedback always override this skill.