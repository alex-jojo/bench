# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the order's attributes and the store's rules.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If not a first order, check if the subtotal meets the threshold (d). If true, apply "CNY 20 off".
3. If neither applies, check if the order was placed on a weekend (f). If true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od04-h12**: "Double points" applies when the customer's first order status (a) is true.
- **OD-od04-h09**: "CNY 20 off" applies if the subtotal (d) meets the threshold.
- **OD-od04-h11**: "Free shipping" applies if the order is placed on a weekend (f).
- **OD-od04-h07**: "Free shipping" applies if the order includes a store-brand item (e) and is placed on a weekend (f).

## Execution Checklist
1. **Check first-order status (a)**: 
   - If `a` is true → Apply "Double points".
   - If `a` is false → Proceed to next condition.
2. **Check subtotal (d)**: 
   - If `d` is true (subtotal ≥ CNY 200) → Apply "CNY 20 off".
   - If `d` is false → Proceed to next condition.
3. **Check weekend placement (f)**: 
   - If `f` is true (Saturday/Sunday) → Apply "Free shipping".
   - If `f` is false → Apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (a → d → f).
- Verify that all facts are accounted for and that the default is used when no conditions are met.
- If the order includes a store-brand item (e) and is placed on a weekend (f), "Free shipping" applies even if the subtotal is below the threshold.
- The default "No promotion" is applied only when none of the conditions are met.