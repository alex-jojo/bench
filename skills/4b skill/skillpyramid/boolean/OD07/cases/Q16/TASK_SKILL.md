# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion for an order based on predefined conditions evaluated in sequence.

## Possible Strategies
Evaluate the three conditions in order: 
1. Check if the order is a first order (a) and the customer is a member (b) → "Double points".
2. Check if the order was placed via the app (c) or has a subtotal ≥ CNY 200 (d) → "CNY 20 off".
3. Check if the order includes a store-brand item (e) and was placed on Saturday/Sunday (f) → "Free shipping".
If none of the conditions are true, apply the default "No promotion".

## Retrieved Lessons
- **OD-od07-h08**: If the order is placed via the app (c) and has a subtotal ≥ CNY 200 (d), apply "CNY 20 off".
- **OD-od07-h01**: If the customer is a member (b) and placed via the app (c), apply "CNY 20 off".
- **OD-od07-h13**: If the order was placed on Saturday/Sunday (f), apply "Free shipping".

## Execution Checklist
1. **Check Condition 1**: Is the order a first order (a) and is the customer a member (b)? 
   - If true → Apply "Double points".
   - If false → Proceed to next condition.
2. **Check Condition 2**: Is the order placed via the app (c) or has a subtotal ≥ CNY 200 (d)? 
   - If true → Apply "CNY 20 off".
   - If false → Proceed to next condition.
3. **Check Condition 3**: Does the order include a store-brand item (e) and was placed on Saturday/Sunday (f)? 
   - If true → Apply "Free shipping".
   - If false → Apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order. 
- Default applies only when all three conditions are false.
- Ensure all six facts (a–f) are used exactly once across conditions.
- The order day (f) is only relevant for condition 3.
- The product brands (e) are only relevant for condition 3.