# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order conditions evaluated in sequence, with "No promotion" as the default if all conditions fail.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if first order (a) and store-brand item (e) are both true → "Double points"
2. Verify app usage (c) and subtotal threshold (d) combination → "Free shipping"
3. Assess weekend placement (f) with membership status (b) → "CNY 20 off"

## Retrieved Lessons
- Use "Double points" for new customers with store-brand items (a and e)
- Prioritize member status and first order conditions (a and b)
- Consider app usage, store-brand items, and weekend placements (c, e, f)

## Execution Checklist
1. **Check first order and store-brand item (a and e):**
   - Confirm `prior_completed_orders` is 0 (a = true)
   - Verify `product_brands` includes store-brand item (e = true)
   - If both true, apply "Double points" promotion

2. **Check app usage and subtotal threshold (c and d):**
   - Confirm `order_channel` is "App" (c = true)
   - Verify `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ CNY 200 (d = true)
   - If both true, apply "Free shipping" promotion

3. **Check weekend placement and membership (f and b):**
   - Confirm `order_day` is Saturday/Sunday (f = true)
   - Verify `membership_status` is "Member" (b = true)
   - If both true, apply "CNY 20 off" promotion

4. **Default to "No promotion" if all conditions fail**

## Cautions
- Conditions must be evaluated in exact order
- Subtotal thresholds require separate verification
- Weekend placements need day-of-week confirmation
- Ensure all facts (a, b, c, d, e, f) are uniquely used across conditions
Current observations and environment feedback always override this skill.