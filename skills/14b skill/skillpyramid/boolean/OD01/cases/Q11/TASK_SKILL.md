# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Promotion Selection based on order attributes and sequential condition evaluation

## Possible Strategies
Evaluate three predefined conditions in order using customer order facts, applying the first matching promotion. If none match, apply the default promotion.

## Retrieved Lessons
- **sequential-promotion-evaluation**: Emphasizes strict condition prioritization and promotion mapping consistency across all scenarios.
- **OD-od01-h16**: First order (a) and weekend (f) triggers "CNY 20 off".
- **OD-od01-h17**: Membership (b) and subtotal ≥ CNY 200 (d) triggers "CNY 20 off".
- **OD-od01-h13**: App order (c) and subtotal ≥ CNY 200 (d) triggers "CNY 20 off".

## Execution Checklist
1. **Parse Order Facts**:
   - a: prior_completed_orders = 0 → true
   - b: membership_status = "Member" → true
   - c: order_channel = "Website" → false
   - d: merchandise_subtotal ≥ CNY 200 → true
   - e: product_brands includes store-brand → true
   - f: order_day = "Saturday" → true

2. **Evaluate Conditions in Order**:
   - **Condition 1**: a AND b (first order and member) → true
   - **Condition 2**: d AND e (subtotal ≥ CNY 200 and store-brand item) → true
   - **Condition 3**: f (weekend order) → true

3. **Apply First Matching Promotion**:
   - Based on retrieved skills, "CNY 20 off" is the most consistent promotion for conditions involving a, b, d, e, or f.

4. **Default**: If all conditions false, apply "No promotion".

## Cautions
- Ensure all six facts are used exactly once across conditions.
- Verify condition ordering as it determines promotion priority.
- Membership status (b) and subtotal (d) are critical in multiple conditions.
- Avoid assuming conditions not explicitly tied to promotions in retrieved skills.

Current observations and environment feedback always override this skill.