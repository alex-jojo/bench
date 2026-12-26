# Promotion Selection by Condition Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition in the evaluation sequence (a → b → c → d → e → f), defaulting to "No promotion" if all conditions are false.

## Possible Strategies
1. Evaluate conditions in strict order: a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
2. Apply the promotion associated with the first true condition.
3. If no conditions are met, default to "No promotion".

## Retrieved Lessons
- **Condition Evaluation Order**: Conditions are checked sequentially (a → b → c → d → e → f). The first true condition determines the promotion.
- **CNY 20 Off Promotion**: Applies when the first true condition is b (membership) or c (app placement), or d (subtotal ≥200) with e (store-brand) false.
- **Default Behavior**: "No promotion" is selected if all conditions are false.

## Execution Checklist
1. **Check condition a**: Is this the customer's first order?  
   - *Input*: `prior_completed_orders`  
   - *Observation*: `prior_completed_orders = 2` → **False**  
2. **Check condition b**: Is the membership status "Member"?  
   - *Input*: `membership_status`  
   - *Observation*: `membership_status = "Member"` → **True**  
3. **Check condition c**: Was the order placed through the app?  
   - *Input*: `order_channel`  
   - *Observation*: `order_channel = "App"` → **True**  
4. **Check condition d**: Is the subtotal ≥ CNY 200?  
   - *Input*: `merchandise_subtotal_cny_before_discounts_excluding_shipping`  
   - *Observation*: `218 ≥ 200` → **True**  
5. **Check condition e**: Does the order include a store-brand item?  
   - *Input*: `product_brands`  
   - *Observation*: `product_brands = "Third-party brands only"` → **False**  
6. **Check condition f**: Was the order placed on Saturday/Sunday?  
   - *Input*: `order_day`  
   - *Observation*: `order_day = "Wednesday"` → **False**  

**First True Condition**: `b` (membership)  
**Promotion Applied**: "CNY 20 off" (per rule for b or c being first true).

## Cautions
- Assumes the evaluation order (a → b → c → d → e → f) is strictly followed.
- If conditions b or c are true before d, they take precedence over d.
- "CNY 20 off" is applied for b, c, or d (with e false), not for other promotions like "Free shipping".
- Verify subtotal calculations exclude shipping and discounts.

Current observations and environment feedback always override this skill.