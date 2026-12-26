---
name: OD-od12-h08
description: |
  **Skill:**
---

**Skill:**  
If the customer is a "Member" and the order includes a store-brand item, the promotion is **"Double points"**. This overrides other conditions. The order in H08 met this condition (facts **b** and **e**), making **"Double points"** the correct promotion, not **"Free shipping"**. The feedback invalidates the submission of **"Free shipping"** for this case.  

**Unresolved Alternatives:**  
- The structure of the three conditions is not fully determined, but **b AND e** likely maps to **"Double points"**.  
- Other conditions (e.g., **d AND f** or **f alone**) may map to **"Free shipping"** or **"CNY 20 off"**, but they were not triggered here.  

**Instance-Specific Guidance:**  
For future cases, prioritize checking **membership status** and **store-brand items** first, as they directly trigger **"Double points"**. If **"Free shipping"** is submitted, verify whether the order channel (**c**) or other conditions override it.
