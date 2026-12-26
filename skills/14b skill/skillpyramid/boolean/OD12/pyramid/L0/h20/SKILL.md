---
name: OD-od12-h20
description: |
  **Skill:**
---

**Skill:**  
When an order is placed via the app (`c = true`) and includes a store-brand item (`e = true`), the first applicable condition is **`c AND e`**, triggering **"Double points"**. This overrides the default "No promotion" even if other conditions (like `f`) are also met.  

**Observations from H20:**  
- `c` (app) and `e` (store-brand item) are both true → **Condition 1** applies.  
- The submitted "No promotion" is incorrect because **"Double points"** is the correct label.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is not fully determined, but `c AND e` is strongly supported by H20’s feedback.  
- Other conditions (e.g., `f` alone or `d OR f`) remain untested in this case.  

**Future Guidance:**  
Prioritize checking if `c` and `e` are both true first. If so, apply **"Double points"** immediately. Only evaluate other conditions if this one is false.
