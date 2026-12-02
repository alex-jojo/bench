# Determine Store Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order attributes.

## Possible Strategies
Evaluate the three conditions in order: 
1. First order (a) 
2. Membership status (b) 
3. Order channel (c) 
4. Subtotal (d) 
5. Store-brand item (e) 
6. Order day (f) 

The first true condition determines the promotion. If none are true, use the default.

## Retrieved Lessons
- If subtotal ≥ CNY 200 (d) and order is on Saturday (f), "Free shipping" applies.
- A subtotal of CNY 218 meets condition d, triggering "CNY 20 off".
- If the order is placed via the app (c) and on Saturday (f), "Free shipping" applies.
- If the order includes a store-brand item (e) and subtotal ≥ 200 (d), "CNY 20 off" applies.

## Execution Checklist
1. Check if the order is a first order (a). If true, apply "Double points".
2. Check if the customer is a member (b). If true, apply "Double points".
3. Check if the order was placed via the app (c). If true, apply "Double points".
4. Check if the subtotal ≥ CNY 200 (d). If true, apply "CNY 20 off".
5. Check if the order includes a store-brand item (e). If true, apply "CNY 20 off".
6. Check if the order was placed on Saturday (f). If true, apply "Free shipping".
7. If none of the above, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct sequence.
- Verify that each fact (a-f) is used exactly once across the three conditions.
- Current observations and environment feedback always override this skill.