# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion conditions for a store checkout based on six binary facts (a-f) and three prioritized conditions, selecting the first matching promotion or defaulting to "No promotion" if none apply.

## Possible Strategies
1. Parse order facts into the six defined variables (a-f)
2. Evaluate conditions in priority order, checking for the first true condition
3. Select the corresponding promotion label or default if no conditions apply

## Retrieved Lessons
- **promotion-application-logic**: Abstract evaluation of promotion conditions in priority order, ensuring each fact is used exactly once across three conditions
- **OD-od03-h13**: Suggests condition `c AND d` (app + subtotal ≥ 200) maps to "Free shipping"
- **OD-od03-h20**: Indicates `d AND e` (subtotal ≥ 200 + store-brand item) may map to "CNY 20 off" if prioritized first

## Execution Checklist
1. **Parse Order Facts**:
   - a: `prior_completed_orders == 0` → False (2 orders)
   - b: `membership_status == "Member"` → True
   - c: `order_channel == "App"` → True
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → True (218 CNY)
   - e: `product_brands == "Includes a store-brand item"` → True
   - f: `order_day == "Saturday" OR "Sunday"` → False (Wednesday)

2. **Evaluate Conditions in Priority Order**:
   - **Condition 1**: `c AND d` (App + subtotal ≥ 200) → True
     - Maps to "Free shipping" (based on OD-od03-h13)
   - **Condition 2**: `d AND e` (subtotal ≥ 200 + store-brand item) → True
     - Could map to "CNY 20 off" (OD-od03-h20), but only evaluated if Condition 1 is false
   - **Condition 3**: `b` (Membership status) → True
     - Could map to "Double points" if Conditions 1-2 are false

3. **Select First True Condition**:
   - Condition 1 (`c AND d`) is true → Apply "Free shipping"

## Cautions
- **Condition Priority Ambiguity**: The exact order of conditions is not explicitly defined, but retrieved skills suggest `c AND d` is prioritized for "Free shipping"
- **Fact Usage Constraints**: Each of the six facts (a-f) must be used exactly once across the three conditions
- **Default Behavior**: If all conditions are false, default to "No promotion"
- **Membership Override**: In some cases (e.g., OD-od03-h18), "Regular customer" status may block promotions regardless of other criteria

Current observations and environment feedback always override this skill.