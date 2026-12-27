---
name: OD-od03-h01
description: |
  **Skill:**
---

**Skill:**  
If the customer's order is their first order (a is true), the promotion is **"Double points"**.  

**Observations:**  
- The order is a first order (a = true).  
- The first condition (a) is true, so the promotion is applied as "Double points".  
- Other conditions (b, c, e, f) are true but are not evaluated because the first condition is already met.  

**Untested Possibility:**  
If the first condition were not a, but instead a combination of facts (e.g., "b and c"), the promotion might differ. However, the current evidence confirms that **a is true**, so "Double points" is the correct label.  

**Instance-Specific Guidance:**  
Always check condition **a** first. If true, "Double points" applies. If a is false, evaluate subsequent conditions (e.g., membership, app usage, subtotal, store-brand items, or weekend orders).  

**Unresolved Alternative:**  
If the first condition were structured as "a and b", the promotion might still be "Double points" (as both a and b are true). However, the current structure confirms a is sufficient.
