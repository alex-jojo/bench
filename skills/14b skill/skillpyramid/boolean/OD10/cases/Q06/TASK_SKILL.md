# Structured Promotion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six binary facts (a-f) to determine promotions, with the first true condition dictating the outcome. The allowed promotions are "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Parse order details to identify truth values for facts a-f.
2. Evaluate conditions in sequence using fact combinations.
3. Select first matching promotion from conditions.
4. Apply default if no conditions match.

## Retrieved Lessons
- **structured-promotion-evaluation**: Evaluate three ordered conditions using six facts (a-f) to determine promotions, with the first true condition dictating the outcome.
- **OD-od10-h16**: When an order includes a store-brand item (e) and has a merchandise subtotal of at least CNY 200 (d), the promotion applied is "CNY 20 off" (d AND e).
- **structured-promotion-evaluation-pattern**: Define a high-level procedural framework for determining promotions by sequentially evaluating three conditions composed of six binary facts (a-f).

## Execution Checklist
1. **Identify Facts**:
   - a = First order (prior_completed_orders = 0) → TRUE
   - b = Membership is "Member" (membership_status = "Regular customer") → FALSE
   - c = Order placed via app (order_channel = "Website") → FALSE
   - d = Subtotal ≥ CNY 200 (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218) → TRUE
   - e = Includes store-brand item (product_brands = "Includes a store-brand item") → TRUE
   - f = Order placed on weekend (order_day = "Wednesday") → FALSE

2. **Evaluate Conditions in Order**:
   - **Condition 1**: d AND e (Subtotal ≥ CNY 200 AND includes store-brand item) → TRUE (218 ≥ 200 AND includes store-brand item)
   - **Condition 2**: a AND b (First order AND membership is "Member") → FALSE (a is TRUE, b is FALSE)
   - **Condition 3**: e AND NOT f (Includes store-brand item AND NOT weekend order) → TRUE (e is TRUE, f is FALSE), but this condition is evaluated **after** Condition 1, which is already true.

3. **Apply Promotion**:
   - Since Condition 1 (d AND e) is true, apply the corresponding promotion "CNY 20 off".

4. **Default Handling**:
   - If all conditions were false, apply "No promotion".

## Cautions
- Ensure all six facts are uniquely distributed across conditions.
- Verify condition evaluation order strictly follows the sequence.
- Confirm default promotion is only applied when all conditions fail.
- The conditions must use all six facts without overlap.
- The order of evaluation determines promotion priority (e.g., weekend orders override other rules if Condition 3 is prioritized).

Current observations and environment feedback always override this skill.