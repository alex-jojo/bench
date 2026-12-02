# Promotion Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in sequence and applying the first true condition's associated promotion.

## Possible Strategies
Evaluate conditions in the order: a → b → c → d → e → f. Apply "CNY 20 off" if any of these conditions are met in sequence. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **OD-od07-h04**: Apply "CNY 20 off" if store-brand item (e) is the first true condition.
- **CNY-20-off-promotion**: Apply "CNY 20 off" if subtotal (d) meets the threshold and is the first true condition.
- **OD-od07-h17**: Apply "CNY 20 off" for first-time orders (a).
- **od07-h09**: Apply "CNY 20 off" if membership (b) or app placement (c) is the first true condition.
- **condition-evaluation-order**: Conditions must be evaluated strictly in sequence (a → b → c → d → e → f).

## Execution Checklist
1. **Check condition a**: Is this the customer's first order?  
   - *Input*: `prior_completed_orders` (2) → **False**.
2. **Check condition b**: Is the membership status "Member"?  
   - *Input*: `membership_status` ("Regular customer") → **False**.
3. **Check condition c**: Was the order placed through the app?  
   - *Input*: `order_channel` ("App") → **True**.  
   - *Action*: Apply "CNY 20 off" promotion (per od07-h09).
4. **Check condition d**: Is the subtotal ≥ CNY 200?  
   - *Input*: `merchandise_subtotal_cny_before_discounts_excluding_shipping` (86) → **False**.
5. **Check condition e**: Does the order include a store-brand item?  
   - *Input*: `product_brands` ("Includes a store-brand item") → **True**.  
   - *Note*: This is secondary to condition c due to evaluation order.
6. **Check condition f**: Was the order placed on Saturday/Sunday?  
   - *Input*: `order_day` ("Wednesday") → **False**.

## Cautions
- **Condition precedence**: Always evaluate conditions in strict sequence (a → b → c → d → e → f).  
- **Default behavior**: If all conditions are false, apply "No promotion".  
- **Conflicting promotions**: Ensure no higher-priority promotions (e.g., membership-based) override lower-priority ones.  

Current observations and environment feedback always override this skill.