# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes evaluated in sequence.

## Possible Strategies
1. Check if the customer is a first-order (a). If true, apply "Double points".
2. If a is false, check if the customer is a member (b) or includes a store-brand item (e). If true, apply "CNY 20 off".
3. If the above are false, check if the subtotal meets the threshold (d) and the order was placed on Saturday (f). If true, apply "Free shipping".
4. If none of the conditions apply, default to "No promotion".

## Retrieved Lessons
- **OD-od12-h07**: "CNY 20 off" applies if the customer is a member (b) or includes a store-brand item (e).
- **OD-od12-h10**: "Free shipping" applies if the subtotal is ≥200 (d) and the order is on Saturday (f).
- **OD-od12-h17**: "Double points" applies if the customer is a first-order member (a AND b).

## Execution Checklist
1. **Check first-order status (a)**: Is `prior_completed_orders` equal to 0?  
   - If true → Apply "Double points".
   - If false → Proceed to next condition.

2. **Check member or store-brand item (b OR e)**:  
   - Is `membership_status` "Member"?  
   - Or does `product_brands` include "store-brand"?  
   - If true → Apply "CNY 20 off".
   - If false → Proceed to next condition.

3. **Check subtotal and weekend (d AND f)**:  
   - Is `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200?  
   - Is `order_day` "Saturday" or "Sunday"?  
   - If both true → Apply "Free shipping".
   - If false → Default to "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Overriding feedback from the environment takes precedence.
- Each fact (a-f) is used exactly once across the three conditions.
- "Free shipping" is only applicable if both d (subtotal ≥200) and f (Saturday/Sunday) are true.
- "CNY 20 off" is triggered by either b (member) or e (store-brand item), but not both.
- "Double points" is only applicable if a (first-order) and b (member) are both true.