# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions using six binary facts to determine the correct promotion label for an order.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f), each used exactly once. Apply the first true condition; if none are true, use the default promotion. The sequential evaluation pattern is derived from retrieved skills.

## Retrieved Lessons
- **sequential-promotion-evaluation**: Provides abstract pattern for evaluating promotions in sequence, emphasizing strict condition prioritization.
- **OD-od01-h12**: Suggests checking for store-brand items (e) first, then subtotal + weekend (d AND f), then other conditions.
- **OD-od01-h13**: Demonstrates that app usage (c) AND subtotal ≥200 (d) can trigger "CNY 20 off".

## Execution Checklist
1. **Parse order data** into the six defined facts:
   - a: prior_completed_orders = 0
   - b: membership_status = "Member" (false for "Regular customer")
   - c: order_channel = "App" (false for "Website")
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (true for 218)
   - e: product_brands = "Includes a store-brand item" (true)
   - f: order_day = Saturday/Sunday (false for Wednesday)

2. **Evaluate conditions in sequence**:
   - **Condition 1**: e (store-brand item) → "CNY 20 off" (based on OD-od01-h12)
   - **Condition 2**: d AND f (subtotal ≥200 AND weekend) → "Free shipping"
   - **Condition 3**: a AND b (first order AND member) → "Double points"

3. **Select the first true condition**:
   - e is true → apply "CNY 20 off"

4. **Default**: If all conditions false → "No promotion"

## Cautions
- Requires precise mapping of facts to conditions not explicitly provided in the task definition.
- Avoid assuming condition mappings not supported by the problem statement.
- Ensure the order of conditions is strictly followed as per the task's ordered conditions.

Current observations and environment feedback always override this skill.