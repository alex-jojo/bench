# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes and condition evaluation order.

## Possible Strategies
1. Check condition a (first order): if true, apply associated promotion.
2. Check condition b (membership status): if true, apply associated promotion.
3. Check condition c (app order): if true, apply associated promotion.
4. Check condition d (subtotal ≥ CNY 200): if true, apply associated promotion.
5. Check condition e (store-brand item): if true, apply associated promotion.
6. Check condition f (Saturday/Sunday): if true, apply associated promotion.
7. If none apply, use default "No promotion".

## Retrieved Lessons
- Membership status (b) is a high-priority condition that directly triggers "CNY 20 off" when true.
- App orders (c) with subtotal ≥ CNY 200 (d) trigger "CNY 20 off" when both are true.
- First-order status (a) overrides other conditions if true.

## Execution Checklist
- Check if prior_completed_orders = 0 (a): if true, apply associated promotion.
- Check if membership_status = "Member" (b): if true, apply "CNY 20 off".
- Check if order_channel = "App" (c): if true, apply associated promotion.
- Check if merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (d): if true, apply associated promotion.
- Check if product_brands = "Store-brand" (e): if true, apply associated promotion.
- Check if order_day = "Saturday" or "Sunday" (f): if true, apply associated promotion.
- If none apply, select "No promotion".

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).
- "No promotion" is the default only when all conditions are false.
- Verify that condition attributes match exact values (e.g., "Member", "App", "Saturday").
Current observations and environment feedback always override this skill.