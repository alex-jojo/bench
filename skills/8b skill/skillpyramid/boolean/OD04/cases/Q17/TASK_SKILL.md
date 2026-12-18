# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's attributes by evaluating conditions in sequence. The first true condition determines the promotion; if none apply, use the default.

## Possible Strategies
1. **Check for Weekend Placement (f)**: If the order was placed on Saturday/Sunday, evaluate the subtotal threshold.
2. **Check Subtotal Threshold (d)**: If the subtotal meets or exceeds CNY 200, apply "Double points".
3. **Check Membership Status (b)**: If the customer is a member, apply "CNY 20 off".
4. **Default**: If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **od-od04-h10**: Prioritize app placement (c) for "Free shipping", store-brand items (e) for "Double points", and weekend orders (f) for "CNY 20 off".
- **check-subtotal-threshold**: Validate the CNY 200 subtotal requirement for "Double points".
- **od-od04-h09**: Confirm membership (b) and first-order (a) conditions for "Double points".

## Execution Checklist
1. **Check Weekend Placement (f)**:  
   - If `order_day` is "Saturday" or "Sunday", proceed to check subtotal threshold.  
   - If `order_day` is not weekend, skip to next condition.  

2. **Check Subtotal Threshold (d)**:  
   - Use `check-subtotal-threshold` to verify if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ CNY 200.  
   - If true, apply "Double points".  

3. **Check Membership Status (b)**:  
   - If `membership_status` is "Member", apply "CNY 20 off".  

4. **Default**:  
   - If none of the above conditions are met, apply "No promotion".  

## Cautions
- **Condition Order**: Prioritize weekend (f) over subtotal (d) and membership (b) to align with the framework's logic.  
- **Subtotal Validation**: Always delegate subtotal checks to `check-subtotal-threshold` for accuracy.  
- **App Placement**: If the order was placed via app (c), apply "Free shipping" immediately, overriding other conditions.  
- **Store-Brand Items**: Ensure "Double points" is applied for store-brand items (e) if subtotal checks fail.  

Current observations and environment feedback always override this skill.