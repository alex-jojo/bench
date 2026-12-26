# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six customer/order facts to select the first applicable promotion from four options.

## Possible Strategies
1. Map observed order data to the six facts (a-f)
2. Construct three conditions using the facts without repetition
3. Evaluate conditions in order and select the first true one
4. Map the true condition to its corresponding promotion

## Retrieved Lessons
- **promotion-rule-evaluation**: Structured evaluation of three conditions using six facts
- **promotion-evaluation-system-design**: Framework for three-condition evaluation with unique fact usage
- **OD-od04-h18**: Contextual understanding of order facts like app channel, weekend orders, and third-party brands
- **OD-od04-h17**: Example condition structure (a AND b, c AND e, d AND f)
- **OD-od04-h09**: Priority of conditions (b AND f overrides d AND NOT e)

## Execution Checklist
1. **Map order data to facts**:
   - a = (prior_completed_orders == 0) → false (2 orders)
   - b = (membership_status == "Member") → false ("Regular customer")
   - c = (order_channel == "App") → true
   - d = (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200) → true (218 CNY)
   - e = (product_brands includes "store-brand") → false ("Third-party brands only")
   - f = (order_day is Saturday/Sunday) → true

2. **Evaluate conditions in sequence**:
   - **Condition 1**: a AND b → false (a is false)
   - **Condition 2**: c AND e → false (e is false)
   - **Condition 3**: d AND f → true (both facts are true)

3. **Map to promotion**:
   - Condition 3 (d AND f) corresponds to "Free shipping" based on retrieved skill patterns.

4. **Default fallback**:
   - If all conditions were false, apply "No promotion".

## Cautions
- Ensure each of the six facts is used exactly once across conditions
- Order of condition evaluation is critical for correct promotion selection
- Default promotion applies only when all three conditions are false
- Avoid assuming condition mappings not explicitly supported by retrieved skills

Current observations and environment feedback always override this skill.