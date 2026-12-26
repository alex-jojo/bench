# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based promotion selection using six structured facts (a-f) with three prioritized conditions and a default fallback.

## Possible Strategies
Evaluate three prioritized conditions using the six structured facts (a-f). Apply the first true condition in sequence, or default to "No promotion" if none apply.

## Retrieved Lessons
- **promotion-condition-evaluation-framework**: Hierarchical promotion assignment system using six structured facts (a-f) with three prioritized conditions and a default fallback.
- **OD-od08-h01**: When order is placed via the app (c) and includes a store-brand item (e), apply "CNY 20 off".
- **OD-od08-h06**: When merchandise subtotal is ≥ CNY 200 (d) and includes a store-brand item (e), apply "Free shipping".
- **OD-od08-h07**: When merchandise subtotal is ≥ CNY 200 (d) and includes a store-brand item (e), apply "CNY 20 off" before other conditions.

## Execution Checklist
1. **Map order facts to structured conditions**:
   - a: First order (prior_completed_orders = 0) → TRUE
   - b: Membership status = "Member" → TRUE
   - c: Order placed through the app → TRUE
   - d: Merchandise subtotal ≥ CNY 200 → TRUE
   - e: Order includes store-brand item → FALSE (product_brands = "Third-party brands only")
   - f: Order placed on Saturday or Sunday → FALSE (order_day = "Wednesday")

2. **Evaluate conditions in order of priority**:
   - **Condition 1**: Likely uses a, b, and c (first order, member, app) → TRUE
   - **Condition 2**: Likely uses d (subtotal ≥ 200) → TRUE, but e is FALSE, so this condition may not apply
   - **Condition 3**: Likely uses e or f (store-brand item or weekend order) → FALSE

3. **Select first applicable promotion label**:
   - Since Condition 1 (a, b, c) is TRUE, apply "Double points" if this condition maps to it.
   - If Condition 2 (d) is prioritized over Condition 1, apply "CNY 20 off" (based on retrieved skills where d and e triggered "CNY 20 off" or "Free shipping").

4. **Default fallback**:
   - If all conditions are FALSE, apply "No promotion".

## Cautions
- Requires exact mapping of facts to conditions, which may not be fully specified in the task.
- Assumes no conflicting condition overlaps (e.g., multiple conditions could be TRUE, but only the first is applied).
- The exact order of the three conditions is not explicitly defined in the task, which may affect the final promotion selection.

Current observations and environment feedback always override this skill.