---
name: OD-od02-h09
description: |
  **Skill:**
---

**Skill:**  
When an order is placed via the app (c) **and** the merchandise subtotal is ≥ CNY 200 (d), the promotion is **"Double points"**.  

**Observations from H09:**  
- **c** (app) and **d** (subtotal ≥ 200) are true → triggers "Double points".  
- **e** (store-brand item) is true but irrelevant here, as the first condition (c + d) is satisfied.  
- **a** (prior orders = 2), **b** (non-member), and **f** (weekday) are false, ruling out other conditions.  

**Unresolved Alternatives:**  
- Could other combinations (e.g., **e + f** or **a + b**) trigger different promotions? Not in this case, as **e + f** is false (f = Wednesday), and **a + b** is false.  
- The default ("No promotion") is only used if all three conditions are false.  

**Instance-Specific Guidance:**  
Prioritize conditions using **c** and **d** first. If met, apply "Double points". Otherwise, evaluate **e + f** or **a + b**.
