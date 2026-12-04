# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the six boolean facts (a-f) and three ordered conditions.

## Possible Strategies
1. Map order facts to the six boolean variables (a-f)
2. Evaluate three ordered conditions using unique fact combinations
3. Apply the first true condition's promotion, or default to "No promotion" if all fail

## Retrieved Lessons
- **od-od08-h14-logic**: Free shipping applies when merchandise subtotal ≥ CNY 200 (d) AND order includes store-brand item (e)
- **od-od08-h06**: Free shipping applies when order includes store-brand item (e) AND placed on weekend (f)
- **OD-od08-h15**: First-time members (a=1, b=1) placing weekend orders (f=1) should avoid "Double points"
- **evaluate-conditions-and-apply-promotion**: Core logic for evaluating three ordered conditions using all six facts exactly once

## Execution Checklist
1. **Parse order facts**:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false)
   - e = product_brands includes store-brand item (true)
   - f = order_day is Saturday/Sunday (true)

2. **Evaluate conditions in order**:
   - **Condition 1**: (a AND c) → "Free shipping" (from od-od08-h17)
   - **Condition 2**: (b AND f) → "Double points"
   - **Condition 3**: (d AND e) → "CNY 20 off"
   - **Default**: "No promotion"

3. **Apply first true condition**:
   - Condition 1 is true (a=1, c=1) → Apply "Free shipping"
   - If Condition 1 were false, check Condition 2 (b=1, f=1) → "Double points"
   - If Condition 2 were false, check Condition 3 (d=0, e=1) → false → Default "No promotion"

## Cautions
- Conditions must use all six facts exactly once across the three conditions
- Promotion labels are determined by the first true condition in the ordered set
- The "Double points" promotion must be excluded for a=1, b=1, f=1 (as per OD-od08-h15)
- Ensure the order of conditions aligns with the shared evaluation logic

Current observations and environment feedback always override this skill.