# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order by sequentially evaluating conditions and applying the first true condition or defaulting to "No promotion".

## Possible Strategies
Evaluate the order's attributes in the specified sequence: first-time app order (a and c), subtotal and store-brand criteria (d and e), and weekend placement (f). Apply the corresponding promotion based on the first true condition.

## Retrieved Lessons
- **od-od10-h17**: Member app orders without subtotal/store-brand conditions default to "No promotion".
- **od-od10-h03**: Subtotal ≥200 and store-brand items trigger "CNY 20 off".
- **od-od10-h02**: Store-brand items or weekend orders trigger specific promotions.

## Execution Checklist
1. **Check first-time app order (a and c)**:  
   - `prior_completed_orders` = 0 (a) and `order_channel` = "App" (c) → **True**  
   - Apply "Double points" (from od-od10-h13 and od-od10-h17).  
   - **Stop evaluation** as this is the first true condition.

2. **If first condition fails**:  
   - Check subtotal and store-brand criteria (d and e):  
     - `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 (d) → **True**  
     - `product_brands` = "Third-party brands only" (e) → **False**  
     - Condition fails.  

3. **If second condition fails**:  
   - Check weekend placement (f):  
     - `order_day` = "Wednesday" (f) → **False**  
     - Condition fails.  

4. **Default**:  
   - If all conditions fail, select "No promotion".

## Cautions
- Conditions must be evaluated in the exact order specified.  
- Ensure all six facts (a–f) are uniquely applied without overlap.  
- The first true condition overrides subsequent checks.  

Current observations and environment feedback always override this skill.