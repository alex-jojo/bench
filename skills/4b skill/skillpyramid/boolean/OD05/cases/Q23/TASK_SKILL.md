# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the customer's order against specific conditions to determine the applicable promotion, selecting the first true condition in a predefined order or defaulting to "No promotion" if none are met.

## Possible Strategies
1. Check if the customer is a first-time order (a).
2. Check if the merchandise subtotal meets the threshold (d).
3. Check if the order was placed on a weekend (f).
4. Use the default "No promotion" if none of the above conditions are met.

## Retrieved Lessons
- The promotion is determined by the first true condition in the order: a (first order), d (subtotal ≥ 200), f (Saturday/Sunday).
- If the order meets conditions d and f (subtotal ≥ 200 and weekend), "Free shipping" applies.
- If the order meets condition a (first order), "Double points" applies.
- If the order meets condition e (store-brand item), "CNY 20 off" applies.
- The default "No promotion" applies only if all three conditions are false.

## Execution Checklist
1. Check if the customer is a first-time order (a): 
   - If true, apply "Double points".
   - If false, proceed to next condition.
2. Check if the merchandise subtotal is ≥ CNY 200 (d): 
   - If true, apply "CNY 20 off".
   - If false, proceed to next condition.
3. Check if the order was placed on a weekend (f): 
   - If true, apply "Free shipping".
   - If false, apply "No promotion".

## Cautions
- Ensure the conditions are evaluated in the correct order (a → d → f).
- Verify the order day and subtotal values against the provided data.
- If the order includes a store-brand item (e), it may influence the promotion but is only relevant if the first three conditions are false.
- The default "No promotion" applies only if all three conditions are false.