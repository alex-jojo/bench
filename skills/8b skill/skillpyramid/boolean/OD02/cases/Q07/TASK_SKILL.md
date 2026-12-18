# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's conditions using a structured evaluation of facts a, b, c, d, e, and f.

## Possible Strategies
Evaluate the three ordered conditions in sequence:
1. Check if the order is a first order (a), placed via app (c), and the customer is a member (b) → "Double points"
2. Check if the subtotal is ≥200 (d) or the order includes a store-brand item (e) → "Free shipping"
3. Check if the order was placed on a weekend (f) → "CNY 20 off"
If none of the conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od02-h19**: "Double points" requires a (first order), b (member), and c (app). Since the customer is a "Regular customer" (b is false), this condition is not met.
- **OD-od02-h12**: "Free shipping" applies if e (store-brand item) or f (weekend) is true. The order includes a store-brand item (e is true), so this condition is met.
- **Promotion-CNY20off-Conditions**: "CNY 20 off" is triggered by (a AND c), (b OR d), or (e OR f). While (a AND c) is true, the evaluation order prioritizes earlier conditions.

## Execution Checklist
1. **Check for Double points**: 
   - Is this a first order? ✅ Yes (a = true)
   - Is the customer a member? ❌ No (b = false)
   - Was the order placed via app? ✅ Yes (c = true)
   - **Result**: Condition not met (b is false).

2. **Check for Free shipping**: 
   - Is the subtotal ≥200? ❌ No (d = false)
   - Does the order include a store-brand item? ✅ Yes (e = true)
   - **Result**: Condition met (e is true). Apply "Free shipping".

3. **Check for CNY 20 off**: 
   - Was the order placed on a weekend? ❌ No (f = false)
   - **Result**: Condition not met.

**Final Decision**: "Free shipping" is applied because the second condition (e = true) is met and evaluated before the third condition.

## Cautions
- Membership status (b) must be "Member" for "Double points" to apply.
- Subtotal <200 requires checking other conditions (e or f).
- Ensure conditions are evaluated in the correct order to avoid overriding valid promotions.