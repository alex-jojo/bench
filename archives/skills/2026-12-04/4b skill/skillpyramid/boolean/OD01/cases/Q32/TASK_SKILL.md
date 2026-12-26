# Promotion Evaluation Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating order-specific facts in sequence, prioritizing conditions that trigger the first valid promotion rule.

## Possible Strategies
Evaluate conditions in order of precedence (a, b/c, d/e, f). Apply the first true condition's promotion; use the default (CNY 20 off) if all conditions are false.

## Retrieved Lessons
- **evaluate-promotion-conditions**: General condition evaluation logic.
- **OD-od01-h02**: CNY 20 off for store-brand + weekend.
- **OD-od01-h19**: Double points for member + store-brand.

## Execution Checklist
1. **Check condition a (first order)**: The customer has 2 prior orders → false.
2. **Check condition b (membership) AND c (app usage)**: Membership is "Regular customer" → false. App usage is "Website" → false. Combined condition is false.
3. **Check condition d (subtotal ≥ 200) AND e (store-brand item)**: Subtotal is 218 → true. Store-brand item is "Third-party brands only" → false. Combined condition is false.
4. **Check condition f (weekend)**: Order placed on Saturday → true. Apply "CNY 20 off" as the default.

## Cautions
- Ensure conditions are evaluated in strict order (a → b/c → d/e → f).
- Prioritize condition d (subtotal) over weekend (f) if both are true.
- Confirm that all facts are correctly mapped to their respective conditions.
- If the default (CNY 20 off) is applied, ensure it aligns with the store's promotion rules for weekend orders.