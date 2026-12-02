# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on the order's conditions, using the first true condition in the evaluation sequence. Defaults to "No promotion" if all conditions are false.

## Possible Strategies
1. Check if the order includes a store-brand item (e) first.
2. If not, verify if the subtotal meets the CNY 200 threshold (d).
3. If neither applies, confirm if the order was placed on a weekend (f).
4. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **cny-20-off-condition-check**: Sequential evaluation of store-brand items (e), subtotal thresholds (d), and weekend orders (f).
- **od-od01-h20**: Priority to membership/status (b) or subtotal threshold (d) before evaluating other factors.
- **od-od01-h02**: Store-brand items (e) trigger "CNY 20 off" promotion.

## Execution Checklist
1. **Check store-brand item (e)**: The order includes a store-brand item (`product_brands: "Includes a store-brand item"`).  
   - **Condition Result**: True  
2. **Check subtotal threshold (d)**: The subtotal is CNY 218 (`merchandise_subtotal_cny_before_discounts_excluding_shipping: 218`).  
   - **Condition Result**: True (but e is already true)  
3. **Check weekend order (f)**: The order was placed on Saturday (`order_day: "Saturday"`).  
   - **Condition Result**: True (but e is already true)  
4. **Default**: If all conditions are false, apply "No promotion".  

## Cautions
- Conditions must be evaluated in the exact order: **e → d → f**.  
- "CNY 20 off" is applied if any of the conditions (e, d, f) is true and evaluated first.  
- The default "No promotion" applies only if all conditions are false.  

Current observations and environment feedback always override this skill.