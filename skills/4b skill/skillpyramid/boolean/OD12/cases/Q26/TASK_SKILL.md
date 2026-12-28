# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the customer is a first order (a). If true, apply "Double points".
2. Check if the customer is a member (b). If true, apply "Double points".
3. Check if the order was placed via the app (c). If true, apply "CNY 20 off".
4. Check if the subtotal is ≥ CNY 200 (d). If true, apply "CNY 20 off".
5. Check if the order includes a store-brand item (e). If true, apply "Double points".
6. Check if the order was placed on Saturday/Sunday (f). If true, apply "Free shipping".
7. If none apply, use "No promotion".

## Retrieved Lessons
- App orders with subtotal ≥200 trigger "CNY 20 off" (OD-od12-h18)
- Membership or first-order status often qualify for "Double points" (OD-od12-h03, OD-od12-h14)
- Store-brand items and weekend orders may also trigger promotions (OD-od12-h05, OD-od12-h17)

## Execution Checklist
- Check if a = first order (prior_completed_orders = 0). If true → "Double points".
- Check if b = member (membership_status = "Member"). If true → "Double points".
- Check if c = app order (order_channel = "App"). If true → "CNY 20 off".
- Check if d = subtotal ≥200 (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200). If true → "CNY 20 off".
- Check if e = store-brand item (product_brands = "Includes a store-brand item"). If true → "Double points".
- Check if f = weekend (order_day = "Saturday" or "Sunday"). If true → "Free shipping".
- If none apply → "No promotion".

## Cautions
- Conditions must be evaluated in order (a → b → c → d → e → f).
- Ensure all six facts are used exactly once across the three conditions.
- Environment feedback always overrides the skill.