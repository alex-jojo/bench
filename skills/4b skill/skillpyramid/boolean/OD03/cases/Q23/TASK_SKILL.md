# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order characteristics and evaluate conditions in sequence.

## Possible Strategies
Evaluate three prioritized conditions in order. The first true condition determines the promotion; otherwise, use the default. The conditions are checked in the order: (a and e) → "Double points", (d and e) or f → "Free shipping", (b and c) → "CNY 20 off", and default to "No promotion".

## Retrieved Lessons
- If (a and e) is true, the promotion is "Double points" (OD-od03-h05, OD-od03-h14).
- If the order is placed on Saturday or Sunday (f is true) and no other conditions are met, the promotion is "Free shipping" (OD-od03-h11, OD-od03-h06).
- If (b and c) is true, the promotion is "CNY 20 off" (OD-od03-h05).

## Execution Checklist
1. Check if (a and e) is true:
   - a = prior_completed_orders == 0 (true)
   - e = product_brands == "Includes a store-brand item" (true)
   - If true, apply "Double points".
2. If (a and e) is false, check if (d and e) or f is true:
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false)
   - e = product_brands == "Includes a store-brand item" (true)
   - f = order_day == "Saturday" or "Sunday" (true)
   - Since f is true, apply "Free shipping".
3. If neither (a and e) nor (d and e) or f is true, check if (b and c) is true:
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - If true, apply "CNY 20 off".
4. If none of the above conditions are true, apply "No promotion".

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.
- Order evaluation must follow strict priority sequence.
- Current observations and environment feedback always override this skill.