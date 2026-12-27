# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's conditions and facts.

## Possible Strategies
Evaluate the order's conditions in sequence to identify the first true condition, then apply the corresponding promotion. If none are true, use the default promotion.

## Retrieved Lessons
- **OD-od03-h11**: If the order is placed on Saturday (f) and other conditions are false, the promotion is "Free shipping".
- **OD-od03-h15**: If the subtotal is ≥ CNY 200 (d) and includes a store-brand item (e), the promotion is "Free shipping".
- **OD-od03-h14**: If the customer is a first-order (a), the promotion is "Double points".

## Execution Checklist
1. **Check Condition a (First Order)**: 
   - If true, apply "Double points".
   - If false, proceed to next condition.
2. **Check Condition c (Order through App)**: 
   - If true, no direct promotion rule applies; proceed to next condition.
3. **Check Condition d (Subtotal ≥ CNY 200)**: 
   - If true, check if store-brand item (e) is true. 
     - If e is true, apply "Free shipping".
     - If e is false, proceed to next condition.
4. **Check Condition f (Saturday/Sunday)**: 
   - If true, apply "Free shipping".
5. **Default (No Promotion)**: 
   - If none of the above conditions are true, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (a → c → d → f).
- Verify that all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- The default "No promotion" applies only if none of the conditions are met.