# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Promotion Selection based on order attributes and sequential condition checks

## Possible Strategies
Evaluate three ordered conditions using the provided facts, selecting the first true condition. If all conditions are false, apply the default promotion. Each condition combines facts using AND/OR operators.

## Retrieved Lessons
- **sequential-promotion-evaluation**: The core logic involves evaluating ordered conditions in sequence, applying the first true condition to determine the promotion. The order of conditions is critical.
- **OD-od01-h16**: When a (first order) and f (weekend) are true, "CNY 20 off" applies.
- **OD-od01-h17**: When b (member) and d (subtotal ≥ 200) are true, "CNY 20 off" applies.

## Execution Checklist
1. **Parse Facts**: Map the order details to the six facts (a-f):
   - a: prior_completed_orders = 0 → true
   - b: membership_status = "Member" → true
   - c: order_channel = "App" → true
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 → true
   - e: product_brands = "Third-party brands only" → false
   - f: order_day = "Saturday" → true

2. **Evaluate Conditions in Order**:
   - **Condition 1**: e (store-brand item) → false (product_brands is third-party)
   - **Condition 2**: a AND f (first order and weekend) → true (a=0, f=Saturday)
   - **Condition 3**: b AND d (member and subtotal ≥ 200) → true (b=Member, d=218)

3. **Map True Condition to Promotion**:
   - The first true condition (Condition 2: a AND f) triggers "CNY 20 off".

4. **Default**: If all conditions were false, apply "No promotion".

## Cautions
- Ensure each fact is used exactly once across conditions.
- Verify condition ordering as it determines the promotion outcome.
- Confirm that the first true condition is applied, even if subsequent conditions are also true.
- The default "No promotion" applies only when all three conditions are false.

Current observations and environment feedback always override this skill.