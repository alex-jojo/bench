---
name: OD-od02-h20
description: |
  **Skill:**
---

**Skill:**  
If the customer is a **Member** and placed the order via the **App**, apply **"Double points"**. This is supported by observation H20, where `b = true` (Member) and `c = true` (App) triggered "Double points" correctly.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving `d`, `e`, or `a/f`) remain untested in this case.  
- The exact mapping of conditions to labels (e.g., whether "Double points" is the first condition) is inferred from the example but not explicitly confirmed.  

**Instance-Specific Guidance:**  
Prioritize checking `b` and `c` first for "Double points." If false, evaluate combinations of `d` and `e` for "CNY 20 off," then `a` or `f` for "Free shipping." Default to "No promotion" if none apply.
