# Determine Store Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the customer is a first-order (a = true).  
2. If not, check if the customer is a member (b) or includes a store-brand item (e).  
3. If not, check if the subtotal is ≥200 (d) or the order is on weekend (f).  
4. Default to "No promotion" if none of the above apply.

## Retrieved Lessons
- First-order (a) typically triggers "CNY 20 off".  
- Member (b) or store-brand item (e) triggers "CNY 20 off".  
- Subtotal ≥200 (d) or weekend (f) triggers "Free shipping".  
- Default is "No promotion" when none of the conditions are met.

## Execution Checklist
- Check if `prior_completed_orders == 0` (a = true).  
- If false, check if `membership_status == "Member"` (b) or `product_brands == "Includes a store-brand item"` (e).  
- If false, check if `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (d) or `order_day == "Saturday" or "Sunday"` (f).  
- Apply the corresponding promotion label.  
- If all conditions false, default to "No promotion".

## Cautions
- Conditions must be evaluated in strict order.  
- Ensure facts are used exactly once across conditions.  
- Environment feedback always overrides this skill.