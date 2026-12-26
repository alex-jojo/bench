---
name: OD-od05-h13
description: |
  **Skill for Instance H13**
---

**Skill for Instance H13**  
**Observation:** When a customer is a *Member* (b) and placed the order via the *App* (c), the promotion "CNY 20 off" is applied.  

**Supporting Evidence:**  
- In H13, `membership_status = "Member"` (b = true) and `order_channel = "App"` (c = true).  
- The submitted label "CNY 20 off" was confirmed correct, indicating the first condition (likely `b AND c`) triggered this promotion.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `d AND e` for "Free shipping" or `f` for "Double points") may exist but were not evaluated here, as the first condition was true.  
- The exact mapping of remaining facts to conditions remains untested.  

**Instance-Specific Guidance:**  
- For future cases, prioritize checking if `b AND c` are true first. If so, apply "CNY 20 off" immediately.  
- If `b AND c` are false, proceed to evaluate other conditions using the remaining facts.
