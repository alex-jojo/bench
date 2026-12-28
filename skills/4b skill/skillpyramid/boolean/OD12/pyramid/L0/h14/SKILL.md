---
name: OD-od12-h14
description: |
  The customer is a first-time order (a = true), a member (b = true), and the order includes a store-brand item (e = true). The three conditions are evaluated in order. Since **a** (first order) is true, the promotion is determined by this condition. The default \"No promotion\" is incorrect, so the correct promotion must be **\"Double points\"** (as membership and first-time status often qualify for this).
---

The customer is a first-time order (a = true), a member (b = true), and the order includes a store-brand item (e = true). The three conditions are evaluated in order. Since **a** (first order) is true, the promotion is determined by this condition. The default "No promotion" is incorrect, so the correct promotion must be **"Double points"** (as membership and first-time status often qualify for this). 

**Skill:**  
If the customer is a first-time order (a = true), apply **"Double points"**.  
**Unresolved Alternative:** If the three conditions include membership (b = true) or store-brand items (e = true) as the first true condition, the promotion could also be "Double points" or "CNY 20 off" (but "CNY 20 off" requires a subtotal ≥ CNY 200, which is not met here).  
**Instance-specific guidance:** Verify that the first true condition (a, b, or e) aligns with the promotion logic.
