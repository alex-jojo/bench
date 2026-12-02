---
name: OD-od12-h11
description: |
  **Skill:**
---

**Skill:**  
If the customer is a first order (a), a member (b), or placed through the app (c), the promotion is **"CNY 20 off"**.  

**Evidence:**  
- The example order satisfies **a**, **b**, and **c** (first order, member, app order), and the correct promotion was **"CNY 20 off"**.  
- This aligns with the condition that **a OR b OR c** triggers "CNY 20 off".  

**Unresolved Alternatives:**  
- If the order meets **d** (subtotal ≥ 200) or **e** (store-brand item), the promotion would be "Free shipping" or "Double points", respectively.  
- The default "No promotion" applies only if none of the three conditions are met.  

**Instance-Specific Guidance:**  
Check **a**, **b**, or **c** first. If any is true, apply "CNY 20 off". Otherwise, proceed to **d** or **e**.  

**Untested Possibility:**  
The conditions could involve combinations of facts (e.g., **a AND d**), but the example confirms the priority of **a, b, c** over **d, e**.
