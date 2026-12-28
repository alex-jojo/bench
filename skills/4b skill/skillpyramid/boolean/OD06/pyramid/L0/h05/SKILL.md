---
name: OD-od06-h05
description: |
  The customer is a \"Member\" (b) and has a merchandise subtotal of CNY 218 (d), both of which are true. The conditions are evaluated in order, and the first true condition determines the promotion. If the first condition is **(b and d)**, it would trigger \"Double points\". The user submitted \"CNY 20 off\" but received incorrect feedback, ruling out this label. This implies the correct promotion is **\"Double points\"**.
---

The customer is a "Member" (b) and has a merchandise subtotal of CNY 218 (d), both of which are true. The conditions are evaluated in order, and the first true condition determines the promotion. If the first condition is **(b and d)**, it would trigger "Double points". The user submitted "CNY 20 off" but received incorrect feedback, ruling out this label. This implies the correct promotion is **"Double points"**. 

**Skill:**  
If a customer is a "Member" (b) and has a subtotal ≥ CNY 200 (d), the promotion is **"Double points"**. The order day (f) and product brands (e) are irrelevant here, but their falsity confirms they are not used in this condition.  

**Unresolved Alternative:**  
If the first condition were **(d)** alone, "CNY 20 off" would apply. However, the feedback rules this out, so the correct condition must involve **(b and d)**.  

**Instance-Specific Guidance:**  
Prior orders (a is false), app usage (c is false), and store-brand items (e is false) are not factors here. The correct promotion is **"Double points"**.
