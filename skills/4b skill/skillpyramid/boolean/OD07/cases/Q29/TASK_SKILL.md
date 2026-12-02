# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's attributes and the store's rules.

## Possible Strategies
Evaluate the order's conditions in the specified order: first order status, membership, app usage, subtotal, store-brand item, and day of week. Apply the first true condition's promotion; otherwise, use the default.

## Retrieved Lessons
- **OD-od07-h04**: If the order includes a store-brand item (e) and is placed on Saturday (f), apply "CNY 20 off".
- **OD-od07-h08**: If the order is placed via the app (c) and has a subtotal of at least CNY 200 (d), apply "CNY 20 off".
- **OD-od07-h13**: If the order is placed on Saturday (f), apply "Free shipping".

## Execution Checklist
1. **Check if the order is a first order (a) and the customer is a member (b)**:  
   - If both are true, apply "Double points".
   - If either is false, proceed to the next condition.

2. **Check if the order includes a store-brand item (e) and is placed on Saturday (f)**:  
   - If both are true, apply "CNY 20 off".
   - If either is false, proceed to the next condition.

3. **Check if the order was placed via the app (c) or has a subtotal of at least CNY 200 (d)**:  
   - If either is true, apply "Free shipping".
   - If neither is true, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order; avoid conflating overlapping facts.
- Confirm all facts are used exactly once across conditions.
- If the order meets multiple conditions, the first true condition in the sequence determines the promotion.
- Environment feedback always overrides the skill's recommendations.