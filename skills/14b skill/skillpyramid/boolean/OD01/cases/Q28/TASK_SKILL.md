# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Promotion Selection based on ordered conditions and fact combinations.

## Possible Strategies
Evaluate three ordered conditions using available facts, selecting the first true condition; if none are true, apply the default promotion. The conditions are logical combinations of the six order facts (a-f).

## Retrieved Lessons
- **sequential-promotion-evaluation**: Provides pattern for ordered condition evaluation.
- **OD-od01-h16**: Contains relevant terms for order fact parsing.
- **OD-od01-h17**: Includes merchandise subtotal and channel analysis.

## Execution Checklist
1. **Parse Order Facts**:
   - a: First order (prior_completed_orders = 0) → TRUE
   - b: Membership status is "Member" → FALSE (Regular customer)
   - c: Order placed through the app → TRUE
   - d: Merchandise subtotal ≥ CNY 200 → TRUE (218)
   - e: Includes store-brand item → TRUE
   - f: Order placed on Saturday/Sunday → TRUE

2. **Evaluate Conditions in Order**:
   - **Condition 1**: e AND f (store-brand item + weekend) → TRUE
   - **Condition 2**: c AND d (app + subtotal ≥200) → TRUE
   - **Condition 3**: a AND b (first order + membership) → FALSE

3. **Select First Matching Promotion**:
   - Condition 1 (e AND f) is TRUE → Apply "Free shipping"
   - Conditions 2 and 3 are not evaluated as Condition 1 is the first true.

4. **Default**:
   - If all conditions are FALSE, apply "No promotion".

## Cautions
- Must ensure each fact is used exactly once across conditions.
- Order evaluation sequence is critical; changing the sequence may alter the promotion outcome.
- If Condition 1 (e AND f) is not explicitly defined as the first condition, reassess based on task-specific condition order.

Current observations and environment feedback always override this skill.