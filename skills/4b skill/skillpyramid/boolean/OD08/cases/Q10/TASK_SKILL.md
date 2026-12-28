# Promotion Assessment Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order attributes evaluated in a specific sequence.

## Possible Strategies
1. Check if the order was placed on Saturday or Sunday (f). If true, apply "Free shipping".
2. If not, check if the order includes a store-brand item (e). If true, apply "Double points".
3. If not, check if the merchandise subtotal meets the threshold (d). If true, apply "CNY 20 off".
4. If none of the conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od08-h07**: Applies "Free shipping" when the order is placed on Saturday/Sunday (f).
- **OD-od08-h04**: Applies "Double points" when the order includes a store-brand item (e).
- **OD-od08-h03**: Applies "CNY 20 off" when the merchandise subtotal is ≥ 200 CNY (d).

## Execution Checklist
- **Check order day (f)**: If "Saturday" or "Sunday", apply "Free shipping".
- **Check for store-brand item (e)**: If true, apply "Double points".
- **Check merchandise subtotal (d)**: If ≥ 200 CNY, apply "CNY 20 off".
- **Default**: If none of the above, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in order of precedence (f → e → d).
- Environment feedback may override the framework if conditions are not met.
- The order's membership status (b) and channel (c) are not directly relevant to this framework but may influence other promotions.