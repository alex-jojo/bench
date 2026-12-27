# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the store's promotion based on order conditions using a priority-based evaluation of six facts.

## Possible Strategies
1. Check if the customer is a first-order buyer (a). If true, apply "Double points".
2. Check if the customer is a member (b). If true, apply "CNY 20 off".
3. Check if the order meets: placed via app (c), subtotal ≥ CNY 200 (d), includes store-brand item (e), and placed on Saturday/Sunday (f). If all true, apply "Free shipping".
4. Default to "No promotion" if none of the above conditions are met.

## Retrieved Lessons
- Use sequential condition evaluation (OD-od10-h10) to ensure all six facts are used exactly once.
- Map conditions to promotions based on the task's condition-to-label mapping.
- Prioritize condition order as specified in the task structure.

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a = true).
- Check if `membership_status` is "Member" (b = true).
- Check if `order_channel` is "App", `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200, `product_brands` includes "store-brand", and `order_day` is "Saturday" or "Sunday".
- If none of the above, default to "No promotion".

## Cautions
- Ensure all six facts are used exactly once across conditions.
- Prioritize condition order as specified in the task structure.
- Current observations and environment feedback always override this skill.