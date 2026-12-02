# Promotion Assignment Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct promotion based on order conditions evaluated in a specific sequence.

## Possible Strategies
Evaluate the three conditions in order: 
1. Check if the order is a first order (a) and the customer is a member (b). 
2. Check if the order was placed through the app (c) and the subtotal meets the threshold (d). 
3. Check if the order includes a store-brand item (e) and was placed on a weekend (f). 
If none of the conditions are met, apply the default promotion.

## Retrieved Lessons
- **OD-od02-h11**: Apply "Double points" when the order includes a store-brand item (e) and was placed on a weekend (f). 
- **OD-od02-h12**: Apply "Free shipping" when the order was placed through the app (c) and includes a store-brand item (e). 
- **OD-od02-h10**: Apply "CNY 20 off" when the subtotal meets the threshold (d).

## Execution Checklist
1. Check if the order is a first order (a) and the customer is a member (b). If true, apply "Double points". 
2. If not, check if the order was placed through the app (c) and the subtotal meets the threshold (d). If true, apply "CNY 20 off". 
3. If not, check if the order includes a store-brand item (e) and was placed on a weekend (f). If true, apply "Double points". 
4. If none of the conditions are met, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order. 
- The default "No promotion" applies only if all conditions are false. 
- Ensure the order facts match the evaluated conditions. 
- The promotion rules must be explicitly defined for each condition. 
- The order's membership status, channel, subtotal, and day of the week are critical for condition evaluation.