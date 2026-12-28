# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on predefined conditions and facts.

## Possible Strategies
Evaluate the three ordered conditions in sequence. If any condition is true, apply the corresponding promotion. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **OD-od06-h05**: If a customer is a "Member" (b) and has a subtotal ≥ CNY 200 (d), apply "Double points".
- **OD-od06-h16**: If the order is placed on Saturday (f) and the customer is a member (b), apply "Free shipping".
- **OD-od06-h01**: If all three conditions are false, the default is "Free shipping" (though this conflicts with the problem's default of "No promotion").
- **OD-od06-h02**: If the customer is a member (b), apply "Double points".
- **OD-od06-h18**: If the customer's first order (a) is true, apply "Double points".

## Execution Checklist
1. **Check Condition 1**: Evaluate if (a AND d) is true. 
   - a = false (not first order)
   - d = false (subtotal < 200)
   - **Result**: false

2. **Check Condition 2**: Evaluate if (e AND f) is true.
   - e = false (not store-brand)
   - f = false (not Saturday/Sunday)
   - **Result**: false

3. **Check Condition 3**: Evaluate if (c AND b) is true.
   - c = true (app order)
   - b = false (not a member)
   - **Result**: false

4. **Default**: All conditions are false → Apply "No promotion".

## Cautions
- Ensure all six facts are used exactly once across the three conditions.
- Verify condition syntax and order to avoid misapplication.
- Current observations and environment feedback always override this skill.