# Promotion Chooser

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order conditions and their priority evaluation.

## Possible Strategies
Evaluate conditions in order of priority (a, then next, then third). Use the first true condition; otherwise, default to "No promotion".

## Retrieved Lessons
- Check for first-order status (a) first. If true, apply "CNY 20 off".
- If a is false, check for Saturday (f) or store-brand + weekend (e + f) conditions. If true, apply "Free shipping".
- If none of the above, check for subtotal ≥ 200 (d) and apply "CNY 20 off" if true.

## Execution Checklist
1. Check if `prior_completed_orders` is 0 (a is true). If yes, apply "CNY 20 off".
2. If a is false, check if `order_day` is Saturday (f is true). If yes, apply "Free shipping".
3. If a and f are false, check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d is true). If yes, apply "CNY 20 off".
4. If none of the above, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Do not skip or reorder.
- Ensure that each condition uses unique facts from the six facts (a, b, c, d, e, f).
- Verify that the order's facts align with the condition patterns described in the retrieved skills.
Current observations and environment feedback always override this skill.