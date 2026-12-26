# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions derived from six distinct customer/order facts (a-f) to select the first applicable promotion or default to "No promotion" if all conditions fail.

## Possible Strategies
1. Identify the six binary facts (a-f) from the order details.
2. Define three conditions using non-overlapping combinations of the facts, ensuring all six are used exactly once.
3. Evaluate conditions in sequence: apply the first true condition, or default to "No promotion" if none apply.

## Retrieved Lessons
- **promotion-rule-evaluation**: Structured evaluation of three conditions using six facts (a-f).
- **promotion-evaluation-system-design**: Framework ensuring each fact is used exactly once across conditions.
- **OD-od04-h18**: Context for third-party brands and order channel evaluation.
- **OD-od04-h17**: Example conditions (a AND b, c AND e, d AND f) and default logic.

## Execution Checklist
1. **Identify facts**:
   - a: First order? (prior_completed_orders = 2 → false)
   - b: Membership is "Member"? (status = "Regular customer" → false)
   - c: Order placed via app? (order_channel = "Website" → false)
   - d: Subtotal ≥ CNY 200? (218 → true)
   - e: Includes store-brand item? (brands = "Third-party only" → false)
   - f: Order on Saturday/Sunday? (order_day = "Wednesday" → false)

2. **Define conditions** (based on retrieved examples):
   - **Condition 1**: a AND b (false AND false → false)
   - **Condition 2**: c AND e (false AND false → false)
   - **Condition 3**: d AND f (true AND false → false)

3. **Apply default**: Since all conditions are false, select "No promotion".

## Cautions
- The exact condition structure may vary between instances, but all six facts must be used across the three conditions.
- If any condition uses a single fact (e.g., d alone), it would trigger the corresponding promotion. However, the examples suggest conditions are typically combinations of two facts.
- The order of evaluation is critical; earlier conditions take precedence over later ones.

Current observations and environment feedback always override this skill.