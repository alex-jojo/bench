# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion from the given options based on the order's conditions and default logic.

## Possible Strategies
Evaluate the three ordered conditions in sequence, applying the first true condition. If all are false, use the default promotion. Conditions include order history, membership status, and subtotal thresholds.

## Retrieved Lessons
- Use membership status and first order conditions with subtotal check (from od-od04-h09)
- Validate CNY 200 threshold for promotions (from check-subtotal-threshold)
- Consider Saturday/Sunday order days for promotions (from od-od04-h19)

## Execution Checklist
1. Check if the customer has no prior orders (a = true)
2. Verify membership status (b = true)
3. Evaluate subtotal threshold (d = true)
4. If all conditions are false, default to "No promotion"

## Cautions
Ensure conditions are evaluated in exact order. Subtotal checks require separate validation. Default applies only if all conditions fail.