---
name: OD-od06-h06
description: |
  **Skill:**
---

**Skill:**  
If the customer is a first order (a) and a member (b), the promotion is **"Double points"**.  

**Observations:**  
- The order meets **a** (first order) and **b** (member), triggering the first condition.  
- **e** (store-brand item) and **f** (Saturday) are true but are used in later conditions, which are false.  
- **c** (app) and **d** (subtotal ≥ 200) are false, so they do not affect the outcome.  

**Unresolved Alternatives:**  
- If the first condition were structured as **a** (alone), the same result would apply.  
- The combination of **e** and **f** could trigger "CNY 20 off" if the first condition were false, but this scenario does not test that.  

**Instance-Specific Guidance:**  
Check **a** and **b** first. If both are true, apply "Double points". Otherwise, evaluate subsequent conditions.
