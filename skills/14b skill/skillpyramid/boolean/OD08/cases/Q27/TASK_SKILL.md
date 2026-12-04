# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six distinct facts (a-f) to select the first applicable promotion, defaulting to "No promotion" if none apply.

## Possible Strategies
1. Map order facts to boolean values (a-f)
2. Evaluate conditions in sequence using shared logic
3. Apply the first true condition or default

## Retrieved Lessons
- **od-od08-h14-logic**: Free shipping applies when merchandise subtotal ≥ CNY 200 AND order includes store-brand item (facts d AND e)
- **od-od08-h06**: Free shipping applies when order includes store-brand item (e) AND placed on weekend (f)
- **evaluate-conditions-and-apply-promotion**: Core logic for evaluating ordered conditions with unique fact usage

## Execution Checklist
1. **Identify facts**:
   - a = prior_completed_orders == 0 → `true`
   - b = membership_status == "Member" → `true`
   - c = order_channel == "App" → `false` (Website)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 → `false` (86)
   - e = product_brands includes store-brand → `true`
   - f = order_day is Saturday/Sunday → `false` (Wednesday)

2. **Evaluate conditions in order**:
   - **Condition 1**: (a AND c) → "Free shipping" (uses facts a and c) → `false` (c is false)
   - **Condition 2**: (b AND d) → "Double points" (uses facts b and d) → `false` (d is false)
   - **Condition 3**: (e OR f) → "CNY 20 off" (uses facts e and f) → `true` (e is true)

3. **Apply first true condition**:
   - "CNY 20 off" is selected as the promotion

4. **Verify fact usage**:
   - All six facts (a-f) are used exactly once across conditions

## Cautions
- Ensure conditions use unique facts without overlap
- Verify the order of evaluation as earlier conditions override later ones
- Default to "No promotion" only if all conditions fail

Current observations and environment feedback always override this skill.