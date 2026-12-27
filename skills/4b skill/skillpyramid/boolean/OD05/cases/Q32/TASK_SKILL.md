# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order conditions and prioritization rules.

## Possible Strategies
1. Check if the order was placed on a weekend (Saturday/Sunday).
2. Check if the subtotal meets the CNY 200 threshold.
3. Check if the order is the customer's first order.
4. Apply the first true condition; default to "No promotion".

## Retrieved Lessons
- Weekend orders (Saturday/Sunday) qualify for "Free shipping".
- Subtotal ≥ CNY 200 with store-brand item qualifies for "CNY 20 off".
- First-order customers qualify for "Double points".

## Execution Checklist
- Check if order_day is Saturday/Sunday (fact f): If true, apply "Free shipping".
- Else, check if merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (fact d): If true, apply "CNY 20 off".
- Else, check if prior_completed_orders is 0 (fact a): If true, apply "Double points".
- Else, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order of precedence.
- Weekend promotions take priority over others.
- Current observations and environment feedback always override this skill.