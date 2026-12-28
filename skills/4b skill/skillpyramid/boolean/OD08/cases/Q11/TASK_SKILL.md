# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order conditions to determine the applicable promotion: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Check if the order is a first order (a) → apply "Double points"
2. Check if the subtotal is ≥200 CNY (d) → apply "CNY 20 off"
3. Check if the order was placed on Saturday/Sunday (f) → apply "Free shipping"
4. Default to "No promotion" if none of the above conditions are met

## Retrieved Lessons
- "Free shipping" applies when subtotal ≥200 CNY (OD-od08-h14)
- "Free shipping" also applies on Saturday/Sunday (OD-od08-h07)
- Conditions must be evaluated in strict order (a → d → f)

## Execution Checklist
1. Check if `prior_completed_orders == 0` (first order)
   - If true → apply "Double points"
   - If false → proceed to next condition
2. Check if `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200`
   - If true → apply "CNY 20 off"
   - If false → proceed to next condition
3. Check if `order_day` is "Saturday" or "Sunday"
   - If true → apply "Free shipping"
   - If false → use default "No promotion"

## Cautions
- Conditions must be checked in the specified order (a → d → f)
- Default is only used if all three conditions are false
- Environment feedback always overrides this skill