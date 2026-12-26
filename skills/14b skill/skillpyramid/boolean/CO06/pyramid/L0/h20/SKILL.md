---
name: CO-co06-h20
description: |
  **Skill:**
---

**Skill:**  
If the path contains a directory named `models` and the filename ends with `.py`, assign the label `@example/core`.  

**Observations from H20:**  
- Path: `sdk/src/orders/v1/custom/models/dispatch.py`  
- `models` (directory) and `.py` (filename) are both present.  
- Submission `@example/sdk-tooling` was incorrect, confirming that the presence of `models` and `.py` maps to `@example/core`.  

**Unresolved Alternatives:**  
- The exact conditions for `@example/sdk-tooling` remain ambiguous, as other paths (e.g., `generated/.../file.py`) might trigger it.  
- No evidence yet confirms whether `v2` or `generated` directories override this rule.  

**Instance-Specific Guidance:**  
Prioritize `@example/core` for paths with `models` and `.py` files. Re-evaluate if `v2` or `generated` directories are present.
