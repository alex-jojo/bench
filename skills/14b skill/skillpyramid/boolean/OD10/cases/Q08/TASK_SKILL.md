# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order attributes against three ordered conditions to determine the applicable promotion, using the six predefined facts (a-f) and defaulting to "No promotion" if no conditions are met.

## Possible Strategies
1. Map order attributes to the six facts (a-f) as defined in the task structure.
2. Evaluate conditions in priority order, checking for the first true condition.
3. Apply the corresponding promotion label or default if all conditions are false.

## Retrieved Lessons
- **OD-od10-h15**: Confirmed that `a AND d` (first order + subtotal ≥ CNY 200) triggers "Double points" when other conditions like `e` (store-brand item) are false.
- **OD-od10-h03**: Demonstrated that `e AND d` (store-brand item + subtotal ≥ CNY 200) triggers "CNY 20 off".
- **OD-od10-h06**: Highlighted that conditions may require combinations like `a AND d`, `c AND e`, or `d AND f`, and that the default applies if none are met.

## Execution Checklist
1. **Map Facts**: Confirm the six facts (a-f) based on the order details:
   - a = `prior_completed_orders == 0` (true)
   - b = `membership_status == "Member"` (true)
   - c = `order_channel == "App"` (true)
   - d = `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (true)
   - e = `product_brands == "Store-brand"` (false)
   - f = `order_day == "Saturday" OR "Sunday"` (false)
2. **Evaluate Conditions in Order**:
   - **Condition 1**: Check if `a AND d` is true. If yes, apply "Double points".
   - **Condition 2**: If Condition 1 is false, check if `e AND d` is true. If yes, apply "CNY 20 off".
   - **Condition 3**: If Conditions 1 and 2 are false, check if `d AND f` is true. If yes, apply "Free shipping".
3. **Default**: If all three conditions are false, apply "No promotion".

## Cautions
- The exact order of conditions is critical for correct promotion selection.
- The default "No promotion" is used only when all three conditions are false.
- The six facts must be used exactly once across the three conditions, but their specific groupings are inferred from historical examples.

Current observations and environment feedback always override this skill.