---
name: OD-od04-h11
description: |
  **Skill for Instance H11:**
---

**Skill for Instance H11:**  
When a customer is a **first-time order** (a) and a **Member** (b), the promotion **"Double points"** applies. This combination of facts (a AND b) triggers the first condition, overriding the default "No promotion."  

**Observations:**  
- **a (true)**: First order (prior_completed_orders = 0).  
- **b (true)**: Membership status is "Member."  
- **e (true)**: Includes a store-brand item.  
- **f (true)**: Order placed on Saturday.  

**Unresolved Alternatives:**  
- Other conditions (e.g., e AND f) could also be true, but the first true condition (a AND b) takes precedence.  
- The exact mapping of conditions to labels (e.g., "Double points") is inferred from the feedback that "No promotion" is incorrect.  

**Future Guidance:**  
If a customer is a first-time member (a AND b), apply **"Double points"** regardless of other facts (e.g., store-brand items or weekend orders).
