# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order conditions, prioritizing the first valid condition or defaulting to "No promotion".

## Possible Strategies
1. Check if the customer is a first-time order (a) and placed via the app (c). If true, apply "Double points".
2. If not, check if the merchandise subtotal (d) is at least CNY 200 and the order includes a store-brand item (e). If true, apply "CNY 20 off".
3. If not, check if the customer is a member (b) and the order was placed on a weekend (f). If true, apply "Free shipping".
4. If none of the above conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od09-h10**: Prioritize "Double points" for first-time app orders. If not applicable, check subtotal and store-brand item.
- **OD-od09-h16**: Apply "CNY 20 off" when subtotal ≥ 200 and store-brand item is included, after checking higher-priority conditions.
- **OD-od09-h12**: Apply "Double points" for members under specific conditions, but only if no higher-priority conditions apply.

## Execution Checklist
- **Check a (first-time order)**: `prior_completed_orders == 0` → true.
- **Check c (app order)**: `order_channel == "App"` → false (order is via "Website").
- **Check d (subtotal ≥ 200)**: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → true (218).
- **Check e (store-brand item)**: `product_brands == "Includes a store-brand item"` → true.
- **Check f (weekend order)**: `order_day == "Saturday" or "Sunday"` → false (Wednesday).

## Cautions
- Ensure each fact is used exactly once across conditions.
- Prioritize condition order strictly: first-time/app → subtotal/store-brand → member/weekend → default.
- Do not apply promotions for overlapping conditions unless explicitly stated in the rules.
- Current observations and environment feedback always override this skill.