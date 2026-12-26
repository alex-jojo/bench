---
name: OD-od12-h05
description: |
  **Skill:**
---

**Skill:**  
When evaluating promotions, prioritize conditions that combine membership and order channel first. In this case, the customer is a **Member** (b) and placed the order via the **App** (c), which together trigger a promotion (likely "Double points"). The presence of a store-brand item (e) and weekend order (f) are secondary but do not override earlier conditions.  

**Observations:**  
- **b (Member)** and **c (App)** are true, satisfying a condition that maps to "Double points."  
- The submitted "No promotion" is incorrect because the first true condition (b AND c) applies.  
- **Unresolved:** The exact mapping of conditions to promotions (e.g., "Double points" vs. "CNY 20 off") is not explicitly defined, but the priority of conditions ensures the correct label is not "No promotion."  

**Future Guidance:**  
Check for **Member + App** combinations first, as they likely trigger "Double points." If false, evaluate **store-brand + weekend** (e AND f) for "Free shipping" or other options. Default to "No promotion" only if all conditions fail.  

**Trajectory IDs:** H05 (incorrect submission).
