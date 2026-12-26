---
name: CO-co06-h17
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**
- When the path starts with `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, regardless of deeper directories like `v2`, `generated`, or `models`. 
- The presence of `generated`, `v2`, or `models` in the path (conditions **c**, **d**, **e**) does **not** override condition **a** in this case. 
- Trajectory **H17** confirms that `sdk/tests/payments/...` maps to **@example/payments**, not **@example/core**.

**Unresolved Alternatives:**  
- Could `generated` or `models` directories imply a different team (e.g., **@example/sdk-tooling**)? Not ruled out here, but **a** takes precedence.  
- Further data is needed to confirm if `generated`/`models` in `sdk/tests/` ever maps to a different team.  

**Instance-Specific Guidance:**  
Prioritize **condition a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) over deeper directory components when determining team ownership.
