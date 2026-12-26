---
name: OD-od12-h05
description: |
  **Skill:**
---

**Skill:**  
If the customer is a "Member" and placed the order via the app (facts **b** and **c**), the promotion "CNY 20 off" applies, regardless of other conditions. This combination overrides lower-priority conditions.  

**Observations:**  
- **b** (Member) and **c** (App) are both true.  
- The submitted "No promotion" was incorrect because the combination of **b** and **c** triggers "CNY 20 off" (Condition 2).  
- Other facts (**e**, **f**) are true but irrelevant here, as the first matching condition takes precedence.  

**Unresolved Alternatives:**  
- The exact structure of the three ordered conditions is unclear, but **b** and **c** together likely form a high-priority rule.  
- Other promotions (e.g., "Free shipping" for **d** or "Double points" for **a**) are not triggered here.  

**Instance-Specific Guidance:**  
Prioritize checking **b** (Membership) and **c** (App) first. If both are true, apply "CNY 20 off" immediately.
