---
name: OD-od10-h18
description: |
  **Skill:**
---

**Skill:**  
In this instance, the three conditions are structured as:  
1. **(a AND b)** → false (prior orders exist, but membership is true)  
2. **(c AND d)** → false (ordered via app, but subtotal < CNY 200)  
3. **(e AND f)** → false (includes store-brand item, but not placed on weekend)  

All conditions are false, so the default **"No promotion"** applies.  

**Observations:**  
- The customer has prior orders (¬a), is a member (b), and ordered via app (c).  
- Subtotal < CNY 200 (¬d), includes a store-brand item (e), and ordered on a weekday (¬f).  

**Unresolved Alternatives:**  
- The exact mapping of conditions to promotions (e.g., which condition corresponds to "Double points" or "Free shipping") is not confirmed.  
- Other condition combinations (e.g., using OR instead of AND) could yield different results, but this trajectory supports the current setup.  

**Instance-Specific Guidance:**  
If all three conditions are false, default to **"No promotion"**. Verify that the conditions use all six facts exactly once.
