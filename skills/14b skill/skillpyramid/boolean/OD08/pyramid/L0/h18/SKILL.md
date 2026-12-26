---
name: OD-od08-h18
description: |
  **Skill:**
---

**Skill:**  
If the order was placed on a weekend (f) and the customer is a member (b), but the order was not placed through the app (c) and the subtotal is below CNY 200 (d), the promotion is **"CNY 20 off"** because the second condition (c OR f) is true.  

**Observations from H18:**  
- Fact **b** (Member) and **f** (Saturday) are true.  
- Fact **c** (app) and **d** (subtotal ≥200) are false.  
- The promotion **"CNY 20 off"** was applied, confirming that the condition (c OR f) is triggered.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving **a**, **d**, or **e**) are not tested here but could override this rule in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking if **f** (weekend) or **c** (app) is true for "CNY 20 off" when **b** (Member) holds.
