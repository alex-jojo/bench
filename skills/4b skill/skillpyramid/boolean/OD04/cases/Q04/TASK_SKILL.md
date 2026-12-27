# Promotion Chooser OD04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check first-order status (a): If true, apply "Double points".
2. If a is false, evaluate (c AND d) → "CNY 20 off" if app order and subtotal ≥ 200 CNY.
3. If above fail, check (e AND f) → "Free shipping" if store-brand item and weekend order.
4. Default to "No promotion" if none apply.

## Retrieved Lessons
- First-order status (a) takes priority over other conditions.
- "CNY 20 off" requires app order (c) and subtotal ≥ 200 CNY (d).
- "Free shipping" applies to weekend orders (f) if store-brand item (e) is included.
- Each fact must be used exactly once across conditions.

## Execution Checklist
- Check if `a` (first-order) is true → apply "Double points".
- If false, check if `c` (app) and `d` (subtotal ≥ 200) are true → apply "CNY 20 off".
- If false, check if `e` (store-brand) and `f` (weekend) are true → apply "Free shipping".
- If all false, apply "No promotion".

## Cautions
- Always evaluate conditions in order of priority (a → c/d → e/f).
- Ensure "Double points" is not overridden by other conditions when a is true.
- Verify that "CNY 20 off" only applies to app orders with sufficient subtotal.
- Confirm "Free shipping" is only applied to weekend orders with store-brand items.
- Current observations override this skill's recommendations.