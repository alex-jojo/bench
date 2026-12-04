---
name: OD-od03-h01
description: |
  **Skill:**
---

**Skill:**  
If the customer's first order (a), is a Member (b), and placed via the app (c), then "Double points" applies.  

**Observations:**  
- Trajectory H01 confirms that conditions a, b, and c together trigger "Double points" (correct submission).  
- Other conditions (e.g., e + f for "CNY 20 off" or d for "Free shipping") are not evaluated here because the first condition is true.  

**Unresolved Alternatives:**  
- It is unclear if other combinations (e.g., e + f without a/b/c) might also trigger "CNY 20 off" in different cases.  
- The rule for "Double points" is confirmed here but may not be universally exclusive to a/b/c in all scenarios.  

**Instance-Specific Guidance:**  
Prioritize checking a + b + c first for "Double points." If false, evaluate e + f for "CNY 20 off," then d for "Free shipping." Default to "No promotion" otherwise.
