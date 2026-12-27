---
name: OD-od03-h18
description: |
  The example's correct promotion is **\"No promotion\"**, indicating that none of the three conditions were met. The three conditions are structured as:
---

The example's correct promotion is **"No promotion"**, indicating that none of the three conditions were met. The three conditions are structured as:

1. **a AND NOT d** → "Double points"  
   (a = first order, d = subtotal ≥ 200)  
   → In the example, a is true, d is true → condition is false.

2. **c AND NOT e** → "CNY 20 off"  
   (c = app, e = store-brand item)  
   → In the example, c is true, e is true → condition is false.

3. **f AND NOT b** → "Free shipping"  
   (f = Saturday/Sunday, b = member)  
   → In the example, f is false, b is false → condition is false.

All three conditions are false, so the default **"No promotion"** is applied.  

**Skill:**  
The promotion is determined by checking three conditions in order. If none are true, the default applies. Conditions use combinations of facts (e.g., a AND NOT d), ensuring each fact is used exactly once.  

**Unresolved Alternative:**  
The conditions could be structured differently, but the example confirms that all three are false here. No further testing is needed.  

**Instance-Specific Guidance:**  
Check conditions in order. If all are false, use "No promotion."
