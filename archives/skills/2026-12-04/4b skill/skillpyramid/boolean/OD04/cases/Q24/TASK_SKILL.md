# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes and condition evaluation.

## Possible Strategies
1. Check if the customer's first order status (a) is true. If so, apply "Double points".
2. If a is false, check if the order includes a store-brand item (e) and was placed on Saturday/Sunday (f). If both are true, apply "Free shipping".
3. If neither a nor e/f are true, check if the order was placed via the app (c) and includes a store-brand item (e). If both are true, apply "Free shipping".
4. If none of the above conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od04-h12**: "Double points" applies when a is true.
- **OD-od04-h11**: "Free shipping" applies when e and f are true.
- **OD-od04-h20**: "Free shipping" applies when c and e are true.

## Execution Checklist
1. **Check first-order status (a)**: The customer has 2 prior orders, so a is false.
2. **Check store-brand item (e)**: The order includes third-party brands, so e is false.
3. **Check Saturday/Sunday placement (f)**: The order was placed on Saturday, so f is true.
4. **Check app usage (c)**: The order was placed via website, so c is false.
5. **Check subtotal (d)**: The subtotal is 86 CNY, which is below 200, so d is false.
6. **Apply conditions**:
   - a is false → skip "Double points".
   - e is false → skip "Free shipping" (e and f).
   - c is false → skip "Free shipping" (c and e).
   - All conditions fail → default to "No promotion".

## Cautions
- Ensure each fact is used exactly once across conditions.
- Verify order attributes match condition criteria.
- Current observations and environment feedback always override this skill.