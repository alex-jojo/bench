---
name: OD-od01-h10
description: |
  **Skill:**
---

**Skill:**  
When a customer has no prior completed orders (a), is a member (b), and placed the order via the app (c), the promotion is **"Double points"**. This combination of facts (a, b, c) triggers the first condition, overriding other possibilities.  

**Observations:**  
- Trajectory H10 confirms that the first condition (a, b, c) maps to "Double points."  
- Other facts (d, e) and the default ("No promotion") are not tested here but remain viable in other scenarios.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is not fully determined (e.g., whether "a AND b" or "a AND b AND c" is the trigger).  
- The role of the app channel (c) in the promotion is confirmed here but could interact differently with other conditions in other cases.  

**Instance-Specific Guidance:**  
Prioritize checking for the combination of a (first order), b (member), and c (app) first. If true, apply "Double points" regardless of other facts.
