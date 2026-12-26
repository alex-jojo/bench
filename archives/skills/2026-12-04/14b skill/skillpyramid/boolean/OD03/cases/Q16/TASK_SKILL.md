# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion conditions in priority order using order facts (a-f) to select the first matching promotion label from ["Double points", "CNY 20 off", "Free shipping", "No promotion"].

## Possible Strategies
1. Parse order facts into boolean variables (a-f)
2. Check conditions in priority order using available facts
3. Select the first matching promotion from conditions
4. Default to "No promotion" if no conditions match

## Retrieved Lessons
- **promotion-application-logic**: Conditions must be evaluated in strict priority order with each fact used exactly once across conditions.
- **OD-od03-h13**: First condition likely involves `c AND d` (app + subtotal ≥ 200) mapping to "Free shipping".
- **OD-od03-h17**: First condition likely involves `d` (subtotal ≥ 200) mapping to "CNY 20 off".

## Execution Checklist
1. **Parse Facts**:
   - a = False (prior_completed_orders = 2)
   - b = True (membership_status = "Member")
   - c = True (order_channel = "App")
   - d = True (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - e = False (product_brands = "Third-party brands only")
   - f = False (order_day = "Wednesday")

2. **Evaluate Conditions**:
   - **Condition 1**: `c AND d` (App + subtotal ≥ 200) → True → "Free shipping"
   - **Condition 2**: `d AND e` (subtotal ≥ 200 + store-brand item) → False
   - **Condition 3**: `b AND a` (Member + first order) → False

3. **Select Promotion**:
   - First true condition is Condition 1 → Apply "Free shipping"

## Cautions
- Conditions must be evaluated in strict priority order
- Each fact is used exactly once across conditions
- Default is only applied when all conditions fail
- Membership status (b) and order channel (c) may influence condition priority
- Store-brand items (e) and weekend orders (f) are not applicable here

Current observations and environment feedback always override this skill.