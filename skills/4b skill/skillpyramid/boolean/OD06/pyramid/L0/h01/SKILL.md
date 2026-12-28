---
name: OD-od06-h01
description: |
  The example shows that when the three conditions (each combining two distinct facts) are all false, the default promotion (\"Free shipping\") applies. The conditions in this case were structured as:
---

The example shows that when the three conditions (each combining two distinct facts) are all false, the default promotion ("Free shipping") applies. The conditions in this case were structured as:

1. **a (first order) AND d (subtotal ≥ CNY 200)** → False (subtotal is 86 CNY).  
2. **e (store-brand item) AND f (Saturday/Sunday)** → False (order on Wednesday).  
3. **c (app order) AND b (member)** → False (customer is "Regular customer", not a member).  

Since none of the conditions are met, the default ("Free shipping") is applied.  

**Skill:**  
If the three conditions (each combining two distinct facts) are all false, the default promotion ("Free shipping") is applied.  

**Unresolved Alternatives:**  
The conditions could be structured differently (e.g., using a single fact per condition), but the example confirms that the three conditions in this instance depend on combinations of facts like (a + d), (e + f), and (c + b). The exact mapping of facts to conditions remains untested.  

**Instance-Specific Guidance:**  
Check if the order meets any of the three conditions (each using two facts). If not, apply the default.
