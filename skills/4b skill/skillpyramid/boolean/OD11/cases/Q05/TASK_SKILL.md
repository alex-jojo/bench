# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion for an order based on the first true condition from a prioritized set of criteria.

## Possible Strategies
1. Check if the order meets the "CNY 20 off" condition (subtotal ≥ CNY 200 and includes a store-brand item).
2. If not, check if the order qualifies for "Double points" (member and app usage).
3. If not, check if the order was placed on a weekend (Saturday/Sunday).
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- **cny-20-off-store-brand**: Applies "CNY 20 off" when subtotal ≥ CNY 200 and includes a store-brand item.
- **OD-od11-h01**: Evaluates promotions based on membership, app usage, store-brand items, and subtotal thresholds.
- **OD-od11-h18**: Prioritizes "Double points" for members using the app, with fallback to "CNY 20 off" for store-brand items.

## Execution Checklist
1. **Check subtotal and store-brand item**:
   - Is the merchandise subtotal ≥ CNY 200? (d = true)
   - Does the order include a store-brand item? (e = true)
   - If both are true, apply **"CNY 20 off"**.

2. **Check membership and app usage**:
   - Is the customer a member? (b = true)
   - Was the order placed via the app? (c = true)
   - If both are true, apply **"Double points"**.

3. **Check order day**:
   - Was the order placed on Saturday or Sunday? (f = true)
   - If true, apply **"Free shipping"**.

4. **Default**:
   - If none of the above conditions are met, apply **"No promotion"**.

## Cautions
- Conditions are evaluated in strict order: "CNY 20 off" > "Double points" > "Free shipping".
- Ensure all facts are checked against the current order data.
- Environment feedback overrides the skill's logic.