---
name: CO-co02-h01
description: |
  Skill:
---

### Skill:  
**When a file path includes both `v2` and `models` directories, and the filename is not `.py`, the team is not `@example/payments`.**  

This observation is derived from **trajectory H01**, where the path `sdk/src/payments/v2/custom/models/refund.ts` was incorrectly labeled as `@example/payments`. The presence of `v2` and `models` (conditions **d** and **e**) likely overrides the `payments` module detection (condition **a**) in this case, suggesting a different team ownership.  

**Unresolved alternatives**:  
- Whether `v2`/`models` always maps to a specific team (e.g., `@example/core` or `@example/sdk-tooling`) remains untested.  
- The role of `.ts` vs `.py` (condition **f**) in team assignment is unclear but may be relevant.  

**Instance-specific guidance**:  
- Prioritize conditions involving `v2`, `models`, or `generated` if they appear in the path, even if `payments` is present.  
- Confirm if `.ts` files in `models` directories consistently map to a non-`payments` team.
