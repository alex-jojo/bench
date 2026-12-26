# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered promotion conditions using six binary facts (a-f) to select the first applicable promotion, defaulting to "No promotion" if none apply.

## Possible Strategies
1. Parse the order facts into boolean values for a-f
2. Evaluate conditions in strict sequence using the first true condition
3. Map true condition to corresponding promotion label
4. Apply default if all conditions fail

## Retrieved Lessons
- **evaluate-ordered-promotion-conditions**: Provides abstract framework for evaluating conditions in sequence
- **OD-od01-h06**: Confirmed that all conditions failing leads to "No promotion" default
- **OD-od01-h13**: Demonstrated pattern of checking (c AND d) → "CNY 20 off"
- **OD-od01-h09**: Suggested (a AND b) → "Double points" and (e AND f) → "Free shipping"

## Execution Checklist
1. **Check condition 1**: (a AND b) → "Double points"
   - a = first order (prior_completed_orders = 0)
   - b = membership_status = "Member"
   - Current values: a = false (2 prior orders), b = false ("Regular customer")
   - Result: Condition 1 fails

2. **Check condition 2**: (c AND d) → "CNY 20 off"
   - c = order_channel = "App"
   - d = merchandise_subtotal ≥ CNY 200
   - Current values: c = true, d = false (86 < 200)
   - Result: Condition 2 fails

3. **Check condition 3**: (e AND f) → "Free shipping"
   - e = product_brands includes store-brand
   - f = order_day is Saturday/Sunday
   - Current values: e = true, f = false (Wednesday)
   - Result: Condition 3 fails

4. **Apply default**: All conditions failed → "No promotion"

## Cautions
- Must ensure each fact is used exactly once across conditions
- Must respect strict evaluation order of conditions
- Default promotion applies only when all conditions are false
- Avoid assumptions about untested promotion rules
- Verify fact validity before assuming promotion eligibility

Current observations and environment feedback always override this skill.