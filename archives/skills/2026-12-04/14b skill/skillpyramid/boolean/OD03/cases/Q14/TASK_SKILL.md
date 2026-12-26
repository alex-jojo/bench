# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by evaluating ordered conditions based on order metadata facts.

## Possible Strategies
Evaluate three ordered conditions using available facts (a-f), applying the first true condition. If none match, apply the default "No promotion". Conditions must use all six facts exactly once across the three conditions.

## Retrieved Lessons
- **promotion-application-logic**: Provides abstract framework for ordered condition evaluation.
- **OD-od03-h20**: Confirms that the combination of d (subtotal ≥ CNY 200) and e (store-brand item) triggers "CNY 20 off" and overrides other conditions.
- **OD-od03-h13**: Indicates that c (app) and d (subtotal ≥ CNY 200) can trigger "Free shipping" when e (store-brand item) is false.

## Execution Checklist
1. **Parse order metadata**:
   - a = first order (prior_completed_orders = 0) → TRUE
   - b = membership is "Member" → TRUE
   - c = order_channel = "App" → TRUE
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 → TRUE (218)
   - e = product_brands includes store-brand → TRUE
   - f = order_day is Saturday/Sunday → FALSE (Wednesday)

2. **Evaluate conditions in priority order**:
   - **Condition 1**: d (subtotal ≥ 200) AND e (store-brand item) → TRUE (from OD-od03-h20, this maps to "CNY 20 off")
   - **Condition 2**: c (app) AND d (subtotal) → TRUE (but overridden by Condition 1)
   - **Condition 3**: a (first order) AND b (member) → TRUE (but overridden by Condition 1)

3. **Apply first true condition**:
   - Condition 1 (d AND e) is TRUE → Apply "CNY 20 off".

4. **Default fallback**:
   - Only if all three conditions are FALSE → Apply "No promotion".

## Cautions
- **Condition priority is critical**: The order of evaluation determines the result. In this case, d AND e must be evaluated before c AND d.
- **Fact uniqueness**: Each of the six facts (a-f) must be used exactly once across the three conditions. This ensures no overlap in condition definitions.
- **Environment feedback overrides**: If historical feedback contradicts the logic, re-evaluate condition mappings.

Current observations and environment feedback always override this skill.