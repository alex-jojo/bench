# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion for an order based on predefined conditions and their priority.

## Possible Strategies
Evaluate the order attributes against conditions a (first order), b (membership), c (app), d (subtotal), e (store-brand), and f (weekend) in sequence. The first true condition determines the promotion; otherwise, use the default.

## Retrieved Lessons
- **OD-od01-h17**: Prioritize "CNY 20 off" when the subtotal (d) meets the threshold (≥ CNY 200).
- **OD-od01-h13**: Apply "CNY 20 off" if the subtotal (d) is true and the first-order/app conditions (a and c) are false.
- **OD-od01-h19**: Check membership (b) and store-brand (e) logic after subtotal (d) and first-order/app (a/c) conditions.

## Execution Checklist
1. **Check if the order is a first order (a)**: False (prior orders = 2).  
2. **Check membership status (b)**: False (Regular customer).  
3. **Check if order was placed via app (c)**: False (Website).  
4. **Check if subtotal ≥ CNY 200 (d)**: True (218 CNY).  
   - Apply **"CNY 20 off"** promotion.  
5. **Check if order includes store-brand item (e)**: False (Third-party brands only).  
6. **Check if order was placed on Saturday/Sunday (f)**: True (Saturday).  
   - This condition is checked after d, so it does not override the promotion.  

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- Subtotal (d) takes priority over weekend (f) and store-brand (e) conditions.  
- The "CNY 20 off" promotion applies only when d is true and a/c are false.  
- Always verify the order attributes against the conditions in the specified sequence.  

Current observations and environment feedback always override this skill.