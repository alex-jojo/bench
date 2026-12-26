---
name: CO-co03-h20
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is **@example/payments**, regardless of other conditions like `generated` or `.py` files. This takes precedence over other potential labels.  

**Observations from H20:**  
- Path starts with `sdk/src/payments` → satisfies condition **a** (module is `payments`).  
- `generated` and `.py` are present but are **not** the first-matching condition.  
- The correct label is **@example/payments**, not **@example/sdk-tooling**.  

**Unresolved Alternatives:**  
- No evidence rules out other labels for paths that *also* meet multiple conditions (e.g., `generated` + `.py`). Further examples would clarify prioritization.  

**Instance-Specific Guidance:**  
Always prioritize condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) over other conditions. Use `@example/payments` for such paths.
