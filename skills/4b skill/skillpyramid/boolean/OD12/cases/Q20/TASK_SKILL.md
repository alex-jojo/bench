# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order conditions and facts.

## Possible Strategies
Evaluate conditions in order: first check if the customer is a first-order (a), then check if the customer is a member (b) or includes a store-brand item (e), and finally check if the subtotal is ≥CNY 200 (d), includes a store-brand item (e), or is placed on weekends (f). Use the first true condition, or default to "No promotion" if none apply.

## Retrieved Lessons
- **OD-od12-h01**: Conditions are evaluated in order, with a (first order) checked first. If a is true, the promotion is "Double points" if combined with b (member).
- **OD-od12-h17**: First-order members (a AND b) qualify for "Double points".
- **OD-od12-h07**: Members (b) or store-brand items (e) trigger "CNY 20 off".

## Execution Checklist
1. Check if the customer is a first-order (a):  
   - Fact: `prior_completed_orders` = 2 → **False**.
2. Check if the customer is a member (b) or includes a store-brand item (e):  
   - Fact: `membership_status` = "Regular customer" → **False**.  
   - Fact: `product_brands` = "Third-party brands only" → **False**.  
   - **Result**: False.
3. Check if the subtotal is ≥CNY 200 (d), includes a store-brand item (e), or is placed on weekends (f):  
   - Fact: `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 86 → **False**.  
   - Fact: `product_brands` = "Third-party brands only" → **False**.  
   - Fact: `order_day` = "Wednesday" → **False**.  
   - **Result**: False.

## Cautions
- Order of condition evaluation is critical. Ensure facts are mapped correctly to conditions (e.g., e applies to both second and third conditions).
- The default "No promotion" applies only when all conditions are false.
- The customer's membership status and order channel (app) are relevant but do not override the condition order.