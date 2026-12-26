# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on the evaluation of ordered conditions against the order attributes.

## Possible Strategies
1. Evaluate conditions in sequence: a → b → c → d → e → f
2. Apply the promotion associated with the first true condition
3. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- **OD-od07-h09**: Applies "CNY 20 off" when the first true condition is membership (b) or app order (c)
- **CNY-20-off-promotion**: Applies "CNY 20 off" when subtotal ≥200 (d) is the first true condition
- **OD-od07-h11**: Applies "Double points" when membership (b) and weekend (f) are both true
- **OD-od07-h04**: Applies "CNY 20 off" when store-brand item (e) is the first true condition

## Execution Checklist
1. **Check condition a (first order)**: 
   - `prior_completed_orders` = 2 → **false**
2. **Check condition b (membership)**: 
   - `membership_status` = "Member" → **true**
3. **Check condition c (app order)**: 
   - `order_channel` = "App" → **true** (but b is already true)
4. **Check condition d (subtotal ≥200)**: 
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 → **true** (but b is already true)
5. **Check condition e (store-brand item)**: 
   - `product_brands` = "Includes a store-brand item" → **true** (but b is already true)
6. **Check condition f (weekend)**: 
   - `order_day` = "Saturday" → **true** (but b is already true)

**First true condition**: `b` (membership)

**Promotion applied**: "CNY 20 off" (from OD-od07-h09)

## Cautions
- Assumes conditions are evaluated in the specified order (a → b → c → d → e → f)
- Requires accurate mapping of order attributes to condition facts
- "Double points" (OD-od07-h11) is not applied because b is the first true condition, overriding the combination of b and f
- "CNY 20 off" is prioritized over other promotions when b or c are the first true conditions
- "No promotion" is only used if all conditions are false