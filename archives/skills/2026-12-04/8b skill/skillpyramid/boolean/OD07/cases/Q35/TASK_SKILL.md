# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Promotion Selection: Determine the applicable promotion based on order conditions evaluated in sequence.

## Possible Strategies
1. Check if the customer's first order (a) is true
2. Verify membership status (b) or app placement (c)
3. Confirm subtotal threshold (d), store-brand item (e), or weekend placement (f)

## Retrieved Lessons
- CNY-20-off-promotion: Applies when subtotal ≥200 (d) is the first true condition
- OD-od07-h09: Applies when membership (b) or app placement (c) is the first true condition
- OD-od07-h11: Applies when membership (b) and weekend (f) are both true
- OD-od07-h17: Applies when first order (a) is the first true condition
- OD-od07-h04: Applies when store-brand item (e) is the first true condition

## Execution Checklist
1. Check if `a` (first order) is true: 
   - `prior_completed_orders` = 2 → **False**
2. Check if `b` (membership) or `c` (app) is true: 
   - `membership_status` = "Regular customer" → **False**
   - `order_channel` = "Website" → **False**
3. Check if `d` (subtotal ≥200), `e` (store-brand), or `f` (weekend) is true: 
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 86 → **False**
   - `product_brands` = "Third-party brands only" → **False**
   - `order_day` = "Saturday" → **True (f)**

Since `f` is the first true condition but no promotion rule explicitly applies to weekend placement alone, default to "No promotion".

## Cautions
- Assumes conditions are evaluated in the specified order (a → b → c → d → e → f)
- Requires accurate tracking of condition priority and fact exclusivity
- Weekend (f) alone does not trigger any promotion based on retrieved skills
- Default "No promotion" applies when no conditions a-e are true