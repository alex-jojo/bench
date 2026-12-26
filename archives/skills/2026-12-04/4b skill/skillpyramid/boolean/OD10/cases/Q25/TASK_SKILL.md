# Promotion Selector Based on Sequential Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the options based on the order's attributes and sequential condition evaluations.

## Possible Strategies
Evaluate three conditions in order. Each condition uses unique facts (a, b, c, d, e, f). The first true condition determines the promotion. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **OD-od10-h03**: If membership (b) and subtotal (d) are true, apply "CNY 20 off".
- **OD-od10-h16**: If subtotal (d), store-brand item (e), and weekend (f) are true, apply "CNY 20 off".
- **OD-od10-h01**: If none of the conditions are met, default to "No promotion".

## Execution Checklist
1. **Check Condition 1**: a (first order) AND c (app).  
   - a = false (prior orders = 2)  
   - c = false (order channel = Website)  
   - **Result**: false  

2. **Check Condition 2**: b (membership) AND d (subtotal ≥ 200).  
   - b = false (membership = Regular customer)  
   - d = true (subtotal = 218)  
   - **Result**: false  

3. **Check Condition 3**: e (store-brand item) AND f (weekend).  
   - e = true (product_brands = Includes a store-brand item)  
   - f = false (order_day = Wednesday)  
   - **Result**: false  

4. **Default**: All conditions false → apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order.  
- Verify that each fact (a, b, c, d, e, f) is used exactly once across conditions.  
- Current observations and environment feedback always override this skill.