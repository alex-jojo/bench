# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion from the given options based on the order's attributes and condition evaluation order.

## Possible Strategies
Evaluate the three conditions in sequence: 
1. Check if the customer is a first-order member (a AND b). 
2. Check if the order is via app (c) and subtotal ≥ CNY 200 (d). 
3. Check if the order includes a store-brand item (e) or is placed on weekends (f). 
If none apply, default to "No promotion".

## Retrieved Lessons
- **OD-od12-h01**: Conditions are checked in order. If a AND b are true, "Double points" applies. 
- **OD-od12-h07**: If the customer is a member (b), "CNY 20 off" applies. 
- **OD-od12-h04**: If a and d are true, "CNY 20 off" applies. 

## Execution Checklist
1. **Check if a (first order) is true**: 
   - `prior_completed_orders` = 2 → **False**.
2. **Check if b (member) is true**: 
   - `membership_status` = "Regular customer" → **False**.
3. **Check if c (app) is true**: 
   - `order_channel` = "Website" → **False**.
4. **Check if d (subtotal ≥ 200) is true**: 
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 86 → **False**.
5. **Check if e (store-brand item) is true**: 
   - `product_brands` = "Third-party brands only" → **False**.
6. **Check if f (weekend) is true**: 
   - `order_day` = "Wednesday" → **False**.

Since all conditions are false, apply the default promotion: **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in strict order. 
- Confirm all facts are correctly interpreted (e.g., "Regular customer" negates membership status). 
- The correct label is confirmed by feedback, but other conditions remain untested. 
- If the first condition were true, "Double points" would apply. 
- If any condition were true, the default would not be used. 
Current observations and environment feedback always override this skill.