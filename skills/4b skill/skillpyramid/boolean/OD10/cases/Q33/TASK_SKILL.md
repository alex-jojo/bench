# Promotion Sequencer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the order subtotal meets the CNY 200 threshold (d). If true, apply "CNY 20 off".
2. If not, check if the order includes a store-brand item (e). If true, apply "Double points".
3. If not, check if the order was placed on Saturday/Sunday (f). If true, apply "Free shipping".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- Condition evaluation must follow the order: d → e → f.
- "CNY 20 off" corresponds to d (subtotal ≥200).
- "Double points" corresponds to e (store-brand item).
- "Free shipping" corresponds to f (Saturday/Sunday).
- Default is "No promotion" when none of the conditions are true.

## Execution Checklist
1. Check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200:
   - If true, return "CNY 20 off".
   - If false, proceed to next check.
2. Check if `product_brands` includes store-brand items:
   - If true, return "Double points".
   - If false, proceed to next check.
3. Check if `order_day` is Saturday or Sunday:
   - If true, return "Free shipping".
   - If false, proceed to next check.
4. If all checks fail, return "No promotion".

## Cautions
- Conditions must be evaluated in the exact order: d → e → f.
- Ensure all six facts are used exactly once across conditions.
- Environment feedback always overrides this skill.