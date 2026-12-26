---
name: OD-od04-h06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the customer's first order (`a` is true), the promotion is **"Double points"**, regardless of other factors. This is supported by observation **H06**, where `a` was true and the correct label was "Double points". Other conditions (e.g., `e` or `d`) are not evaluated if `a` is true.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions (e.g., whether `a` alone or in combination with other facts triggers "Double points") remains ambiguous.  
- It is unclear if `e` or other facts could override this rule in cases where `a` is false.  

**Instance-Specific Guidance:**  
Prioritize checking `a` (first order) first. If true, apply "Double points" immediately. Do not evaluate other conditions unless `a` is false.
