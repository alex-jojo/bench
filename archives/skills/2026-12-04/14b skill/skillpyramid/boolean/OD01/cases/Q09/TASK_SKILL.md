# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions using order facts to select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"].

## Possible Strategies
1. Parse order attributes into boolean facts a-f
2. Evaluate three ordered conditions sequentially using fact combinations
3. Apply the first true condition's corresponding promotion
4. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- **sequential-promotion-evaluation**: Conditions must be evaluated in strict order, with the first true condition determining the promotion.
- **OD-od01-h16**: First order (a=true) + weekend (f=true) triggers "CNY 20 off".
- **OD-od01-h12**: Store-brand item (e=true) triggers "CNY 20 off"; if false, check d AND f for "Free shipping".
- **OD-od01-h13**: App order (c=true) + subtotal ≥200 (d=true) triggers "CNY 20 off".

## Execution Checklist
1. **Parse Facts**:
   - a = prior_completed_orders == 0 → True
   - b = membership_status == "Member" → False
   - c = order_channel == "App" → True
   - d = merchandise_subtotal >= 200 → False
   - e = product_brands includes store-brand → True
   - f = order_day is Saturday/Sunday → True

2. **Evaluate Conditions in Order**:
   - **Condition 1**: e (store-brand item) → True → Apply "CNY 20 off"
   - **Condition 2**: d AND f (subtotal ≥200 AND weekend) → False
   - **Condition 3**: a AND c (first order AND app) → True but not evaluated as Condition 1 was true

3. **Apply Promotion**:
   - First true condition (e) maps to "CNY 20 off"

## Cautions
- Conditions must be evaluated in the exact specified order.
- Default "No promotion" only applies when all conditions are explicitly false.
- Ensure each fact is used exactly once across the three conditions (no overlaps).
- Historical examples suggest e (store-brand item) is a high-priority condition.

Current observations and environment feedback always override this skill.