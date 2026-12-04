---
name: OD-od05-h10
description: |
  **Skill for Instance H10**
---

**Skill for Instance H10**  
If the customer's first order (`a = true`), the promotion is **"Double points"**.  

**Observations:**  
- In H10, `prior_completed_orders = 0` (fact `a` is true), and the correct promotion was **"Double points"**.  
- Other facts (e.g., `d = true` for subtotal ≥ CNY 200) are irrelevant here because the first condition (`a`) takes precedence.  

**Unresolved Alternatives:**  
- It is unclear whether `a` alone is sufficient for "Double points" or if other conditions (e.g., `a AND b`) might also apply. This example does not test combinations involving `b` or other facts.  

**Instance-Specific Guidance:**  
Prioritize fact `a` (first order) as the primary trigger for "Double points". Do not assume interactions with other facts unless explicitly tested.
