# Determine Store Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes and condition evaluation.

## Possible Strategies
1. Evaluate conditions in order: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).
2. Use the first true condition's promotion.
3. Apply default "No promotion" if all conditions are false.

## Retrieved Lessons
- If b (member) and d (subtotal ≥ 200) are true, apply "Double points".
- If f (Saturday/Sunday) is true, apply "Free shipping".
- If a (first order) is true, apply "Free shipping".
- Default is "Free shipping" if all conditions are false.

## Execution Checklist
1. Check if a (first order) is true: `prior_completed_orders == 0` → false.
2. Check if b (member) is true: `membership_status == "Member"` → false.
3. Check if c (app) is true: `order_channel == "App"` → false.
4. Check if d (subtotal ≥ 200) is true: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → true.
5. Check if e (store-brand item) is true: `product_brands == "Store-brand"` → false.
6. Check if f (Saturday/Sunday) is true: `order_day == "Saturday" or "Sunday"` → false.

Since d is true, apply the promotion associated with d. Based on retrieved lessons, "Double points" is the correct promotion when d is true and other conditions are false.

## Cautions
- Ensure conditions are evaluated in order.
- Verify facts align with the task's structure.
- Use default only when all conditions are false.
Current observations and environment feedback always override this skill.