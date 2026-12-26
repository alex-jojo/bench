---
name: CO-co09-h04
description: |
  **Provisional Skill for Path-to-Team Mapping**
---

```markdown
**Provisional Skill for Path-to-Team Mapping**

If the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly `payments`** (regardless of deeper subdirectories), assign to `@example/payments`. This is determined by **Fact a** (directory structure) and confirmed by trajectory H04. 

**Unresolved Alternatives**:  
- Paths under `sdk/tests/` but **not** in `payments` (e.g., `sdk/tests/auth/`) may map to other teams, but no evidence is provided here.  
- Files ending in `.py` (Fact f) or containing `generated`/`v2`/`models` (Facts c/d/e) could trigger other conditions, but these are not tested in this case.  

**Instance-Specific Guidance**:  
Prioritize **Fact a** (payments directory) first, then evaluate deeper structure or filename if a is false. Use `@example/core` as a fallback unless another condition explicitly matches.
```
