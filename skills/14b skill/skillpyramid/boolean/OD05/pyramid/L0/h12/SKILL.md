---
name: OD-od05-h12
description: |
  **Skill:**
---

**Skill:**  
If the customer is a first-time orderer (`a`), a member (`b`), and placed the order via the app (`c`), apply **"Double points"**. This combination of facts (a, b, c) is sufficient to trigger the promotion regardless of other factors like subtotal or product brands.  

**Observations from H12:**  
- `a`, `b`, and `c` are all **true** in this case.  
- The order subtotal (`d`) and weekend placement (`f`) are **false**, but they are irrelevant here since the first condition is met.  
- The presence of a store-brand item (`e`) is **true** but does not override the first condition.  

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., involving `e` or `d`) might also trigger "Double points" in other cases. This example only confirms the priority of `a ∧ b ∧ c`.  
- No feedback contradicts the rule, but a single example cannot confirm exclusivity.  

**Instance-Specific Guidance:**  
For future cases, prioritize checking `a ∧ b ∧ c` first. If true, apply "Double points" immediately. Only evaluate other conditions if this combination is false.
