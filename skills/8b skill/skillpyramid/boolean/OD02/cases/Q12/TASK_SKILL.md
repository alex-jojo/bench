# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the order's conditions using a structured evaluation process.

## Possible Strategies
1. Evaluate conditions in sequence: 
   - First check if the customer's first order (a), membership status (b), and app placement (c) are true.
   - If not, check if the subtotal (d) or store-brand item (e) are true.
   - If not, check if the order was placed on a weekend (f).
2. Apply the first true condition's promotion.
3. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **OD-od02-h19**: "Double points" applies to first-order app customers with membership.
- **Promotion-CNY20off-Conditions**: "CNY 20 off" applies if (a AND c), (b OR d), or (e OR f) is true.
- **OD-od02-h12**: "Free shipping" applies if e or f is true.
- **OD-od02-h18**: "CNY 20 off" applies if d and e are true.
- **OD-od02-h11**: "No promotion" applies if e and f are true with d and b false.

## Execution Checklist
1. **Check first condition (a, b, c):**  
   - a = false (prior orders = 2)  
   - b = false (membership status = "Regular customer")  
   - c = true (order placed through app)  
   → Condition not met.

2. **Check second condition (d, e):**  
   - d = false (subtotal = 86 < 200)  
   - e = false (product brands = "Third-party brands only")  
   → Condition not met.

3. **Check third condition (f):**  
   - f = true (order day = "Saturday")  
   → Condition met.

4. **Apply promotion based on first true condition:**  
   - Since f is true, evaluate promotions associated with weekend orders.  
   - **Promotion-CNY20off-Conditions** and **OD-od02-h12** both reference e or f conditions.  
   - **Promotion-CNY20off-Conditions** explicitly states "CNY 20 off" applies if (e OR f) is true.  
   - **OD-od02-h12** suggests "Free shipping" for e or f, but feedback rules out this option.  
   → Final promotion: **"CNY 20 off"**.

## Cautions
- Ensure conditions are evaluated in strict order; earlier conditions override later ones.
- Verify all six facts (a, b, c, d, e, f) are used exactly once across conditions.
- Avoid assuming "Free shipping" applies if "CNY 20 off" is explicitly triggered by (e OR f).
- If feedback rules out "CNY 20 off", re-evaluate conditions and default to "No promotion".