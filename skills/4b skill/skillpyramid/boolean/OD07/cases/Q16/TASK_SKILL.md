# Promotion Decision Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the order's attributes and the store's condition-based promotion rules.

## Possible Strategies
1. Check if the customer is a first-time order (a). If true, apply "CNY 20 off".
2. If not a first-time order, check if the customer is a member (b) or placed via the app (c). If either is true, apply "CNY 20 off".
3. If neither of the above conditions are met, check if the order meets any of the following:
   - Subtotal ≥ 200 (d)
   - Includes a store-brand item (e)
   - Placed on a weekend (f)
   If any of these are true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **CNY-20-OFF-PROMOTION**: The promotion "CNY 20 off" applies when conditions like (member + store-brand), (store-brand + weekend), or (subtotal + weekend) are met.
- **OD-od07-h02**: When the subtotal is ≥200 and no other conditions are met, "Free shipping" is applied.
- **OD-od07-h09**: A first-time order (a) triggers "CNY 20 off".
- **OD-od07-h14**: Weekend orders (f) trigger "Free shipping" if other conditions are not met.

## Execution Checklist
1. **Check if the customer is a first-time order (a)**:
   - If `prior_completed_orders == 0`, apply "CNY 20 off".
   - Else, proceed to next condition.
2. **Check if the customer is a member (b) or placed via the app (c)**:
   - If either is true, apply "CNY 20 off".
   - Else, proceed to next condition.
3. **Check if the order meets any of the following**:
   - Subtotal ≥ 200 (d): If true, apply "Free shipping".
   - Includes a store-brand item (e): If true, apply "Free shipping".
   - Placed on a weekend (f): If true, apply "Free shipping".
   - If none are true, proceed to next condition.
4. **Default**:
   - If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure the order attributes are evaluated in the correct sequence (a → b/c → d/e/f).
- Verify that the order day is checked for weekends (Saturday/Sunday).
- If the order includes third-party brands, the "CNY 20 off" condition based on store-brand items (e) is not met.
- The subtotal must be ≥200 for "Free shipping" to apply if other conditions are not met.
- Environment feedback always overrides the skill's recommendations.