# Promotion Evaluation Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition evaluation, using the first true condition or defaulting to "No promotion".

## Possible Strategies
Evaluate the three conditions in order, using the first true condition to determine the promotion. If none are true, apply the default.

## Retrieved Lessons
- Use condition-evaluation-in-order to check facts a (first order), b (membership), d (subtotal ≥200), and other relevant facts.
- "Double points" applies if a is true and is the first true condition.
- "CNY 20 off" applies if b is true and is the first true condition.
- "Free shipping" applies if e (store-brand) and f (weekend) are both true.
- Default to "No promotion" if all conditions are false.

## Execution Checklist
1. **Check if the customer has no prior orders (a):**  
   - `prior_completed_orders` is 2 → **False**  
2. **Verify membership status as "Member" (b):**  
   - `membership_status` is "Regular customer" → **False**  
3. **Confirm order placement through app (c):**  
   - `order_channel` is "Website" → **False**  
4. **Check if subtotal is ≥ CNY 200 (d):**  
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping` is 218 → **True**  
5. **Check if order includes store-brand item (e):**  
   - `product_brands` is "Third-party brands only" → **False**  
6. **Check if order was placed on Saturday/Sunday (f):**  
   - `order_day` is "Wednesday" → **False**  

**Evaluate conditions in order:**  
- Condition 1 (a): **False**  
- Condition 2 (b): **False**  
- Condition 3 (d): **True**  

**Result:** Apply "CNY 20 off" promotion based on condition d being the first true condition.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → d).  
- "CNY 20 off" is applied only if d is the first true condition.  
- Double-check the subtotal value to confirm it meets the threshold.  
- If all conditions are false, default to "No promotion".