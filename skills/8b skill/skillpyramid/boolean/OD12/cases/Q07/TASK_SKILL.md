# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order conditions in sequence to determine the applicable promotion based on customer and order attributes.

## Possible Strategies
1. Check if the customer's first order (a) and membership status (b) are both true for "Double points".
2. Verify if membership (b), app placement (c), or subtotal (d) meets the criteria for "CNY 20 off".
3. Confirm if store-brand item (e) and weekend placement (f) qualify for "Free shipping".
4. Default to "No promotion" if none of the conditions are met.

## Retrieved Lessons
- **OD-od12-h08**: "Double points" applies only if both first order (a) and membership (b) are true. Membership status is false here, so this condition is skipped.
- **condition-evaluation-cny20off**: "CNY 20 off" applies if membership (b), app placement (c), or subtotal (d) is true. App placement (c) is true, so this condition is met.
- **OD-od12-h10**: "Free shipping" requires store-brand (e) and weekend (f) conditions. Neither is true here, so this condition is skipped.

## Execution Checklist
1. **Check first order and membership (a AND b)**:  
   - a: `prior_completed_orders = 0` → **True**  
   - b: `membership_status = "Regular customer"` → **False**  
   - Result: **False** (Double points not applicable)  

2. **Check membership, app, or subtotal (b OR c OR d)**:  
   - b: **False**  
   - c: `order_channel = "App"` → **True**  
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping = 86` → **False**  
   - Result: **True** (CNY 20 off applicable)  

3. **Check store-brand and weekend (e AND f)**:  
   - e: `product_brands = "Includes a store-brand item"` → **True**  
   - f: `order_day = "Wednesday"` → **False**  
   - Result: **False** (Free shipping not applicable)  

4. **Default**: If all conditions fail, apply "No promotion".  

## Cautions
- Conditions must be evaluated in strict priority order: **a AND b > b OR c OR d > e AND f**.
- Store-brand (e) and weekend (f) conditions are only evaluated if prior conditions fail.
- The "CNY 20 off" promotion applies even if subtotal (d) is below CNY 200, as long as app (c) is true.

Current observations and environment feedback always override this skill.