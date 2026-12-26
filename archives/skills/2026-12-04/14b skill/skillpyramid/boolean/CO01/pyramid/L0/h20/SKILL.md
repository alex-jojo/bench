---
name: CO-co01-h20
description: |
  **Skill:**
---

**Skill:**  
When the path starts with `sdk/tests/` (condition b), the label is **@example/quality**, regardless of other factors like `generated` or `.py`. This overrides any subsequent conditions (e.g., `generated` or `v2`).  

**Supporting Trajectory ID:** H20  
**Unresolved Alternative:** If a path includes `sdk/tests/` and `generated`, but also `v2` or `models`, further rules may apply, but the first true condition (b) takes precedence here.  

**Future Guidance:**  
- **@example/quality** applies to all paths starting with `sdk/tests/`.  
- Avoid assuming `generated` or `.py` alone determine the label in this context.  
- Default to **@example/core** only if none of the conditions (a, b, c, d, e, f) are met.
