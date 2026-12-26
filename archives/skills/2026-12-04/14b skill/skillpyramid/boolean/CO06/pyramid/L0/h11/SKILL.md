---
name: CO-co06-h11
description: |
  **Skill:**
---

**Skill:**  
If the file path starts with `sdk/tests/` (condition **b**), the team is **@example/quality**, regardless of whether the directory after `sdk/tests/` is `payments` (condition **a**). This overrides **a** in the evaluation order.  

**Supporting Trajectory:**  
- **H11** shows that even though `a` is true (`sdk/tests/payments/...`), the presence of `b` (starting with `sdk/tests/`) assigns the file to **@example/quality**.  

**Unresolved Alternatives:**  
- It is unclear whether **a** (payments directory) would take precedence if **b** were false.  
- The role of **f** (`.py` files) or other conditions (**c**, **d**, **e**) in team assignment remains untested in this case.  

**Instance-Specific Guidance:**  
Always prioritize condition **b** (paths starting with `sdk/tests/`) for **@example/quality**. Use **a** only if **b** is false.
