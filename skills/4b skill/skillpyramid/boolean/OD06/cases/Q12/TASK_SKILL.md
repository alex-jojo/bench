# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes and condition evaluation.

## Possible Strategies
Evaluate three conditions in sequence: 
1. Check if (a and d) is true (first order and subtotal ≥ CNY 200). 
2. Check if (e and f) is true (store-brand item and Saturday/Sunday). 
3. Check if (c and b) is true (app order and member status). 
Use the first true condition. If all false, apply "No promotion".

## Retrieved Lessons
- If (b and d) is true, "Double points" applies (OD-od06-h05). 
- If (f) is true, "Free shipping" applies (OD-od06-h16). 
- If all three conditions are false, default to "No promotion" (OD-od06-h01).

## Execution Checklist
1. **Check (a and d):** 
   - a = false (prior orders = 2 → not first order)
   - d = false (subtotal = 86 < 200)
   → Condition 1 is false.

2. **Check (e and f):** 
   - e = false (product brands = "Third-party brands only")
   - f = true (order day = Saturday)
   → Condition 2 is false.

3. **Check (c and b):** 
   - c = true (order channel = App)
   - b = false (membership status = "Regular customer")
   → Condition 3 is false.

All three conditions are false → Apply **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in strict order. 
- "Free shipping" may apply if (f) is true and no other conditions override it. 
- "Double points" requires (b and d) to be true. 
- Always verify environment feedback overrides all logic.