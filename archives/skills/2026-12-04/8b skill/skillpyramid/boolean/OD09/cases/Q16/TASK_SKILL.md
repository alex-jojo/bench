# Order Promotion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
Evaluate the three ordered conditions sequentially. The first true condition determines the promotion. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **od-od09-h02**: "CNY 20 off" applies when conditions c (app) and d (subtotal ≥ CNY 200) are met.
- **od-od09-h11**: "Double points" applies when conditions b (membership) and d (subtotal ≥ CNY 200) are met.
- **od-od09-h18**: "CNY 20 off" applies when conditions c (app) or d (subtotal ≥ CNY 200) are the first true condition.

## Execution Checklist
1. **Check condition c (app) and d (subtotal ≥ CNY 200)**: 
   - If true, apply "CNY 20 off".
2. **Check condition b (membership) and d (subtotal ≥ CNY 200)**: 
   - If true, apply "Double points".
3. **Check condition e (store-brand item) or f (Saturday/Sunday)**: 
   - If true, apply "Free shipping" (if applicable).
4. **Default to "No promotion"** if all conditions are false.

## Cautions
- Conditions must be evaluated in strict priority order.
- Ensure all six facts (a-f) are used exactly once across conditions.
- Default applies only if all conditions are false.
- Feedback about incorrect labels must be respected.