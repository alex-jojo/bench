# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion based on order conditions using a prioritized evaluation of three conditions. If all conditions are false, use the default "No promotion".

## Possible Strategies
1. Evaluate the three ordered conditions using the condition-order-evaluator
2. Apply the promotion associated with the first true condition
3. Use "No promotion" as default if all conditions are false

## Retrieved Lessons
- Use condition-order-evaluator to prioritize conditions (d, e, f) for CNY 20 off
- Apply Double points when app (c) or store-brand (e) conditions are met
- Ensure store-brand (e) and subtotal (d) conditions are prioritized before weekend (f)

## Execution Checklist
- Check if store-brand item (e) is present
- Verify merchandise subtotal meets CNY 200 threshold (d)
- Confirm order was not placed on weekend (f)
- If any of e/d/f are true, apply corresponding promotion
- If all conditions false, default to "No promotion"

## Cautions
- Conditions are evaluated in the order d > e > f
- Store-brand (e) and subtotal (d) conditions take priority
- Default selection requires all three conditions to be false
- Ensure condition-order-evaluator is configured with d, e, f as primary conditions

Current observations and environment feedback always override this skill.