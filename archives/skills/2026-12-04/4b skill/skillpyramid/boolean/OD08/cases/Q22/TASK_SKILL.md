# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if the order includes a store-brand item (e). If true, apply "Double points".
2. If not, check if the customer is a member (b) and subtotal ≥ CNY 200 (d). If both true, apply "Double points".
3. If not, check if it's a first-order (a) placed via app (c). If both true, apply "Double points".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- Prioritize "Double points" for store-brand items (e) first.
- "Free shipping" conditions (e.g., Saturday orders) are secondary and only apply if "Double points" is not met.
- Ensure conditions are evaluated in strict order to avoid conflicts.

## Execution Checklist
- Check if `product_brands` includes a store-brand item (e). ✅ True (Includes a store-brand item)
- If not, verify `membership_status` is "Member" (b) and `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d). ❌ False (Membership is "Regular customer", subtotal is 86)
- If not, confirm `prior_completed_orders` is 0 (a) and `order_channel` is "App" (c). ❌ False (Prior orders = 2)
- If all conditions fail, default to "No promotion".

## Cautions
- Conditions must be evaluated in the specified order. Do not skip or reorder checks.
- "Free shipping" and "CNY 20 off" promotions are only applicable if "Double points" conditions are not met.
- Current observations and environment feedback always override this skill.