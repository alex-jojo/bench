# Condition-Based Promotion Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the first true condition's promotion when evaluating order criteria in sequence.

## Possible Strategies
1. Evaluate the three ordered conditions in sequence: a (first order), then b (membership) or c (app) or d (subtotal ≥200), then e (store-brand item) or f (weekend).
2. Apply the promotion associated with the first true condition.
3. If no conditions are true, apply "No promotion".

## Retrieved Lessons
- **Condition-based-promotion-assignment**: Evaluates conditions in sequence and applies the first true condition's promotion.
- **OD-od02-h13**: Applies "Double points" when a (first order) and c (app) are true.
- **OD-od02-h10**: Applies "CNY 20 off" when d (subtotal ≥200) is true.
- **OD-od02-h12**: Applies "Free shipping" when c (app) and e (store-brand item) are true.

## Execution Checklist
1. **Check condition a (first order)**: If true, apply "Double points".
2. **Check condition b (membership) or c (app) or d (subtotal ≥200)**: 
   - If any is true, apply "CNY 20 off".
3. **Check condition e (store-brand item) or f (weekend)**: 
   - If any is true, apply "Free shipping".
4. **If none of the above, apply "No promotion"**.

## Cautions
- Ensure conditions are evaluated in strict order (a → b/c/d → e/f).
- Verify that each fact is used exactly once across conditions.
- Use environment feedback to override any assumptions.