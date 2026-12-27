# Determine Promotion Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes evaluated in sequence.

## Possible Strategies
1. Check if the order meets the first condition (a and c): first-time order placed via app.  
2. If not, check the second condition (d and e): subtotal ≥ CNY 200 and includes store-brand item.  
3. If not, check the third condition (f): order placed on Saturday/Sunday.  
4. If none apply, default to "No promotion".

## Retrieved Lessons
- **OD-od09-h10**: "Double points" applies when a (first-order) and c (app) are true.  
- **OD-od09-h12**: "Double points" applies when b (member) is true, c (app) is false, d (subtotal) is false, and f (weekend) is false.  
- **OD-od09-h13**: "CNY 20 off" applies when e (store-brand item) is true and f (weekend) is true.  

## Execution Checklist
1. **Check a and c**:  
   - `a` (first-order): `prior_completed_orders == 0` → **true**  
   - `c` (app): `order_channel == "App"` → **true**  
   → **Apply "Double points"** (first condition met).  

2. **Check d and e**:  
   - `d` (subtotal ≥ 200): `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → **true**  
   - `e` (store-brand item): `product_brands == "Third-party brands only"` → **false**  
   → **Skip** (first condition already applies).  

3. **Check f**:  
   - `f` (weekend): `order_day == "Wednesday"` → **false**  
   → **Skip** (first condition already applies).  

4. **Default**: "No promotion" (not required here).  

## Cautions
- Conditions must be evaluated in the specified order (a and c → d and e → f).  
- Ensure each fact (a, b, c, d, e, f) is used exactly once across the three conditions.  
- If multiple conditions are true, the first one in the sequence takes precedence.  
- The initial observation's membership status (b) does not override the first condition (a and c).  

Current observations and environment feedback always override this skill.