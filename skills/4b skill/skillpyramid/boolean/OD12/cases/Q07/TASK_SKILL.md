# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied to an order based on the first true condition among a, b, c, d, e, f, or the default "No promotion".

## Possible Strategies
1. Check conditions in order: a (first order), b (member), c (app), d (subtotal ≥ CNY 200), e (store-brand item), f (Saturday/Sunday).
2. Use the label associated with the first true condition.
3. If all conditions are false, use "No promotion".

## Retrieved Lessons
- If a (first order) is true, promotion is "Double points".
- If b (member) and c (app) are true, promotion is "CNY 20 off".
- If d (subtotal ≥ CNY 200), e (store-brand), and f (weekend) are true, promotion is "Free shipping".
- Default is "No promotion" if all conditions are false.

## Execution Checklist
1. Check if a (prior_completed_orders = 0) is true:
   - If true, select "Double points".
   - Else, proceed.
2. Check if b (membership_status = "Member") is true:
   - If true, select "Double points".
   - Else, proceed.
3. Check if c (order_channel = "App") is true:
   - If true, select "CNY 20 off".
   - Else, proceed.
4. Check if d (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200) is true:
   - If true, select "CNY 20 off".
   - Else, proceed.
5. Check if e (product_brands = "Includes a store-brand item") is true:
   - If true, select "Free shipping".
   - Else, proceed.
6. Check if f (order_day = "Saturday" or "Sunday") is true:
   - If true, select "Free shipping".
   - Else, use "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Earlier conditions override later ones.
- Ensure all facts are correctly mapped to their respective conditions.
- Environment feedback always overrides the skill's recommendations.