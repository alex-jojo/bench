---
name: CO-co11-h04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is **@example/payments**, regardless of deeper directories like `v2` or file extensions like `.py`.  

**Supporting Trajectory ID:** H04  
**Unresolved Alternatives:**  
- The presence of `v2` (d) and `.py` (f) might suggest `@example/sdk-tooling`, but condition **a** takes precedence.  
- No evidence yet confirms whether `v2` or `models` (e) would override **a** in other cases.  

**Instance-Specific Guidance:**  
Prioritize **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over deeper directory components (d, e) or file types (f). Default to `@example/core` only if **a**, **b**, and **c/d/e/f** combinations all fail.
