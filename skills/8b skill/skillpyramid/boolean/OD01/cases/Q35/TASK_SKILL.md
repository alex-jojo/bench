# Determine Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies promotion rules based on order facts by reusing shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) checks while incorporating task-specific context.

## Possible Strategies
Evaluate the three conditions in sequence: 
1. Check if the merchandise subtotal before discounts and shipping is ≥ CNY 200 (fact d)
2. Verify if the order includes a store-brand item (fact e)
3. Confirm if the order was placed on Saturday or Sunday (fact f)

If any condition is true, apply the corresponding promotion. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- Use the shared condition evaluation logic for d, e, and f facts
- Conditions must be evaluated in the specified order (d → e → f)
- The default "No promotion" is only used when all conditions are false
- Task-specific context like membership status (b) and first-order status (a) do not override the promotion decision

## Execution Checklist
1. Check if fact d (subtotal ≥200) is true:
   - Current subtotal: 86 CNY → False
2. If d is false, check fact e (store-brand item):
   - Product brands: Third-party only → False
3. If e is false, check fact f (weekend order):
   - Order day: Saturday → True
4. Apply promotion based on first true condition:
   - Fact f is true → Apply "Free shipping"

## Cautions
- Conditions must be evaluated in the specified order (d → e → f)
- Ensure accurate extraction of facts from order data
- The default "No promotion" is only used when all conditions are false
- Do not override promotion mapping rules from shared condition evaluation

Current observations and environment feedback always override this skill.