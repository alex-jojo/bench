# Promotion Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. **Check if the customer is a member (b) and placed via app (c)**: If true, apply "Double points".
2. **Check if the subtotal is ≥ CNY 200 (d)**: If true, apply "CNY 20 off".
3. **Check if the order was placed on Saturday (f)**: If true, apply "Free shipping".
4. **Default to "No promotion"** if all conditions are false.

## Retrieved Lessons
- **OD-od09-h10**: "Double points" for first-time app orders (a and c). If not, check subtotal (d) or store-brand item (e).
- **OD-od09-h16**: "CNY 20 off" for subtotal ≥ 200 (d) and store-brand item (e).
- **OD-od09-h01**: "Free shipping" for orders placed on Saturday (f).

## Execution Checklist
- **Check condition 1**: Is the customer a member (b) and placed via app (c)?  
  - **b = true**, **c = true** → Condition 1 is true → Apply **"Double points"**.
- **Check condition 2**: Is the subtotal ≥ CNY 200 (d)?  
  - **d = true** → Condition 2 is true → Apply **"CNY 20 off"**.
- **Check condition 3**: Is the order placed on Saturday (f)?  
  - **f = false** → Condition 3 is false.
- **Default**: All conditions false → Apply **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in order.  
- Verify that each fact (a, b, c, d, e, f) is used exactly once across conditions.  
- Current observations and environment feedback always override this skill.