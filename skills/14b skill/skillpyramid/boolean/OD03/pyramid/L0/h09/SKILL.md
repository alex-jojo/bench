---
name: OD-od03-h09
description: |
  **Skill for Instance H09**
---

**Skill for Instance H09**  
If the customer’s first order (`a = true`) and placed on a weekend (`f = true`), apply **Double points**.  

**Observations**  
- `a` (first order) and `f` (weekend) are both true.  
- Other facts (`b`, `c`, `d`, `e`) are false, so no other conditions apply.  
- The default "No promotion" is overridden by the first valid condition.  

**Unresolved Alternatives**  
- The exact mapping of conditions to promotions (e.g., whether `a AND f` → "Double points") is inferred from feedback, but alternative mappings (e.g., `a` alone → "Double points") remain plausible without explicit rules.  

**Cite:** Feedback for H09 confirms "No promotion" is incorrect, implying a promotion applies when `a` and `f` are true.
