# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions derived from six customer/order facts (a-f) to select the first applicable promotion from four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Parse the six binary facts (a-f) from the order data.
2. Define three conditions using non-overlapping combinations of the facts, ensuring all six are used exactly once.
3. Evaluate conditions in sequence: apply the first true condition's corresponding promotion.
4. If no conditions are true, apply the default "No promotion".

## Retrieved Lessons
- **promotion-rule-evaluation**: Structured evaluation of three conditions using six facts, with each fact used exactly once across conditions.
- **promotion-evaluation-system-design**: Framework for defining three distinct conditions in priority order, mapping to promotions or a default.
- **promotion-evaluation-framework**: Abstract structure for evaluating conditions in sequence, ensuring exclusive fact usage.

## Execution Checklist
1. **Parse Facts**:
   - a = First order (`prior_completed_orders` = 0) → true
   - b = Membership is "Member" → true
   - c = Order placed via app → true
   - d = Subtotal ≥ CNY 200 → true (218 CNY)
   - e = Includes store-brand item → true
   - f = Order placed on weekend (Saturday) → true

2. **Define Conditions** (based on retrieved skill OD-od04-h17):
   - **Condition 1**: a AND b → true (first order and member)
   - **Condition 2**: c AND e → true (app order and store-brand item)
   - **Condition 3**: d AND f → true (subtotal ≥ 200 and weekend)

3. **Evaluate Conditions in Order**:
   - Condition 1 is true → apply corresponding promotion ("Double points")
   - If Condition 1 were false, evaluate Condition 2, then Condition 3.
   - If all conditions are false, apply "No promotion".

## Cautions
- **Condition Order Matters**: The first true condition determines the promotion. Ensure conditions are evaluated in the correct sequence.
- **Fact Usage**: All six facts must be used exactly once across the three conditions. Overlapping or missing facts invalidate the evaluation.
- **Default Promotion**: Only apply "No promotion" if all conditions are false. Do not assume a promotion unless explicitly triggered by a condition.

Current observations and environment feedback always override this skill.