---
name: CO-co05-h19
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observations from Trajectory H19:**  
- Paths starting with `sdk/tests/` and containing `v2` or `models` directories are assigned to `@example/sdk-tooling`.  
- The presence of `payments` as the immediate subdirectory of `sdk/tests/` (satisfying **a**) does not override this rule.  
- Conditions involving `generated` (**c**) or `.py` files (**f**) are untested in this case.  

**Instance-Specific Guidance:**  
- Prioritize **Condition 1**: `b AND (d OR e)` → `@example/sdk-tooling` (as in H19).  
- If **a** is true but **d OR e** is false, fall back to `@example/payments`.  
- **c** and **f** remain untested; their conditions (e.g., `generated` or `.py`) may map to other teams but require further validation.  

**Unresolved Alternatives:**  
- It is unclear whether `@example/core` or `@example/quality` would apply if **c** or **f** were true.  
- The interaction between **a** and **d/e** (e.g., `sdk/src/payments/v2/...`) is not tested here.
