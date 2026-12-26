# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using available facts to select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"], applying the first true condition.

## Possible Strategies
1. Check for store-brand item (fact e) to trigger "Free shipping" (reusing subtotal validation for other promotions)
2. If false, check first-order (a) and subtotal ≥200 (d) for "CNY 20 off"
3. If false, check member status (b) and app channel (c) for "Free shipping"
4. If all false, default to "No promotion"

## Retrieved Lessons
- **od-od02-h17**: Confirms "Free shipping" applies when store-brand item (e) is present
- **od-od02-h10**: Validates "CNY 20 off" for first-order (a) and subtotal ≥200 (d)
- **check-subtotal-for-cny20-off**: Reused to verify merchandise subtotal threshold for CNY 200

## Execution Checklist
1. Check if order includes store-brand item (e) is true → apply "Free shipping"
2. If e is false, check if first-order (a) and subtotal ≥200 (d) are true → apply "CNY 20 off"
3. If both e and (a,d) are false, check if member status (b) and app channel (c) are true → apply "Free shipping"
4. If all conditions false, apply "No promotion"

## Cautions
- Ensure conditions are evaluated in strict order (e first, then a/d, then b/c)
- Verify fact usage uniqueness across conditions
- Do not assume command availability beyond action space
- "Double points" is not explicitly covered in retrieved skills but may be the default or third condition

Current observations and environment feedback always override this skill.