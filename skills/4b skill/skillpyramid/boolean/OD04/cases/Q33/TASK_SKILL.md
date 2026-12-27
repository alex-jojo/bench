# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the order's attributes to determine the applicable promotion from the allowed options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Check if the customer is a first-time orderer (a = true). If true, apply "Double points".
2. If a is false, check if the merchandise subtotal meets the threshold (d = true). If true and the order does not include a store-brand item (e = false), apply "CNY 20 off".
3. If d is false, check if the order was placed on Saturday or Sunday (f = true). If true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od04-h02**: Applies "CNY 20 off" when the subtotal meets the threshold and no store-brand items are included.
- **OD-od04-h16**: Uses the default "No promotion" when none of the conditions are met.

## Execution Checklist
1. **Check first-order status (a)**:  
   - If `prior_completed_orders = 0`, apply "Double points".  
   - Else, proceed to next condition.  

2. **Check subtotal threshold (d)**:  
   - If `merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200` and `product_brands ≠ "Store-brand"`, apply "CNY 20 off".  
   - Else, proceed to next condition.  

3. **Check weekend placement (f)**:  
   - If `order_day = "Saturday" or "Sunday"`, apply "Free shipping".  
   - Else, apply "No promotion".  

## Cautions
- Ensure conditions are evaluated in strict order (a → d → f). Do not skip or re-evaluate once a condition is met.  
- Confirm that "CNY 20 off" is only applied when the subtotal threshold is met and no store-brand items are included.  
- If the order includes a store-brand item (e = true), "CNY 20 off" is not applicable, even if the subtotal meets the threshold.  
- The default "No promotion" applies only when none of the conditions are satisfied.  

Current observations and environment feedback always override this skill.