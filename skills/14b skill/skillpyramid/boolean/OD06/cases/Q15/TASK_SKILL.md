# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered logical conditions composed of six factual predicates to determine the first applicable promotion, with a fallback to "No promotion" if all conditions fail.

## Possible Strategies
1. Parse order data into the six defined facts (a-f)
2. Evaluate three ordered conditions using the facts
3. Select the first true condition's associated promotion
4. Apply the default promotion if all conditions are false

## Retrieved Lessons
- **OD-od06-h15**: When `f` (weekend order) is true, "Free shipping" applies first, overriding other conditions. This is critical in this case since the order was placed on Saturday.
- **OD-od06-h16**: The combination of `b` (member) and `e` (store-brand item) maps to "CNY 20 off", but only if this condition is evaluated *after* the weekend condition (`f`) is false.
- **OD-od06-h13**: When `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are true, "CNY 20 off" applies, but this depends on the order of condition evaluation.

## Execution Checklist
1. **Check `f` (weekend order)**:
   - `order_day` = "Saturday" → `f` is true
   - If true, apply **"Free shipping"** immediately (as per OD-od06-h15)
2. **If `f` is false**, evaluate `d AND e`:
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 ≥ 200 → `d` is true
   - `product_brands` = "Includes a store-brand item" → `e` is true
   - If both true, apply **"CNY 20 off"** (as per OD-od06-h13)
3. **If neither `f` nor `d AND e` is true**, check `b AND c`:
   - `membership_status` = "Member" → `b` is true
   - `order_channel` = "Website" → `c` is false
   - This condition fails, so proceed to default
4. **Default**:
   - If all conditions fail, apply **"No promotion"**

## Cautions
- The order of conditions is critical: earlier conditions override later ones.
- `f` (weekend) must be checked first, as it directly conflicts with the submitted answer in similar cases.
- The six facts (a-f) must be used exactly once across all conditions.
- Do not assume condition order unless explicitly supported by feedback.

Current observations and environment feedback always override this skill.