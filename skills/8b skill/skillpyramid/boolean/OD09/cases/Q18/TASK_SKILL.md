# Order Promotion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
Evaluate the three ordered conditions (a, c, e) in sequence. The first true condition determines the promotion. If all are false, use the default "No promotion".

## Retrieved Lessons
- **od-od09-h06**: "Double points" is applied when app (c) and store-brand (e) are true.
- **od-od09-h13**: "CNY 20 off" is applied when store-brand (e) is the first true condition.
- **od-od09-h08**: "CNY 20 off" is applied when app (c) and subtotal ≥200 (d) are met.

## Execution Checklist
1. **Check condition a (first order)**: `prior_completed_orders == 0` → True
2. **Check condition c (app placement)**: `order_channel == "App"` → True
3. **Check condition e (store-brand item)**: `product_brands == "Includes a store-brand item"` → True
4. **Evaluate in order**: 
   - Condition a is true → Apply "Double points" (per od-od09-h06 for c and e, but a overrides if true)
   - If a is false, check c → Apply "CNY 20 off" (per od-od09-h08 for c and d, but d is false here)
   - If c is false, check e → Apply "CNY 20 off" (per od-od09-h13)
5. **Default**: If all false → "No promotion"

## Cautions
- Conditions must be evaluated in exact order (a → c → e)
- Subtotal threshold (d) is not met (86 < 200)
- Store-brand (e) and app (c) combinations trigger specific promotions
- Feedback about incorrect labels must be respected