---
name: OD-od11-h20
description: |
  **Skill:**
---

**Skill:**  
If the three conditions (a and b, c and d, e and f) are not met, the default promotion is "No promotion".  

**Explanation:**  
In the given example, the customer's order meets **a** (first order) but **b** (member) is false, **c** (app) is false, **d** (subtotal ≥200) is true, **e** (store-brand) is false, and **f** (Saturday) is true. None of the three conditions (a & b, c & d, e & f) are satisfied, so the default "No promotion" applies.  

**Unresolved Alternatives:**  
- The three conditions might involve different combinations (e.g., a alone, d alone, or f alone).  
- The default could be triggered by other untested scenarios (e.g., orders placed on weekdays with no store-brand items).  

**Instance-Specific Guidance:**  
Check if the three conditions (a & b, c & d, e & f) are met in order. If none are true, default to "No promotion".
