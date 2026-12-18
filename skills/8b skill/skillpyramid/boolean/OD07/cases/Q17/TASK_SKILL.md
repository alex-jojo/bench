# Promotion Selection by Order Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's facts by evaluating conditions in sequence and applying the first true condition.

## Possible Strategies
Evaluate the order facts in the specified sequence: first check if the order was placed on Saturday (f), then check the subtotal (d), and finally check for a store-brand item (e). Use the first true condition's promotion. If all are false, default to "No promotion".

## Retrieved Lessons
- **OD-od07-h09**: If the order is placed on Saturday (f), the promotion is "CNY 20 off".
- **OD-od07-h14**: If the order includes a store-brand item (e) and is placed on Saturday (f), the promotion is "Free shipping".
- **OD-od07-h19**: If the order is placed on Saturday (f) and the subtotal is ≥ CNY 200 (d), the promotion is "Free shipping".
- **OD-od07-h02**: If the subtotal is ≥ CNY 200 (d), the promotion is "CNY 20 off".
- **OD-od07-h10**: If the order is the customer's first (a), the promotion is "Double points".

## Execution Checklist
1. **Check if the order was placed on Saturday (f):**  
   - If true, apply "CNY 20 off" (from OD-od07-h09).  
   - If false, proceed to the next condition.

2. **Check if the subtotal is ≥ CNY 200 (d):**  
   - If true, apply "CNY 20 off" (from OD-od07-h02).  
   - If false, proceed to the next condition.

3. **Check if the order includes a store-brand item (e):**  
   - If true, apply "Free shipping" (from OD-od07-h14).  
   - If false, default to "No promotion".

## Cautions
- **Condition Order Matters:** The promotion is determined by the first true condition in the sequence (f → d → e).  
- **Saturday (f) Conflicts:** If f is true, it may trigger "CNY 20 off" or "Free shipping" depending on other conditions.  
- **Default Rule:** If all conditions are false, use "No promotion" as the default.  
- **Ambiguity in Mapping:** The exact mapping of conditions to promotions may require further data, but the examples guide the selection.  

Current observations and environment feedback always override this skill.