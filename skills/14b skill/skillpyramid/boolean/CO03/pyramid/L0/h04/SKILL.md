---
name: CO-co03-h04
description: |
  **Skill:**
---

**Skill:**  
When a file path starts with `sdk/src/payments/` (satisfying condition **a**), assign it to `@example/payments` immediately, regardless of other conditions like `v2` or `.py` extensions. This overrides lower-priority rules (e.g., `d AND f` for `@example/sdk-tooling`).  

**Evidence:**  
- Trajectory **H04** shows that the path `sdk/src/payments/v2/...` satisfies **a** (immediate `payments` directory after `sdk/src/`), which should map to `@example/payments`. The incorrect submission of `@example/quality` was ruled out, confirming **a** takes precedence.  

**Unresolved Alternatives:**  
- If **a** is false, paths with `v2` and `.py` (e.g., `sdk/tests/.../v2/.../file.py`) might map to `@example/sdk-tooling` (via **d AND f**), but this is untested in the provided data.  
- Paths containing `generated` or `models` (conditions **c** or **e**) would require further validation to confirm their mapping to `@example/core`.  

**Instance-Specific Guidance:**  
[reuse skill: CO-co03-h01 | when: condition **a** is true | provides: team assignment rule for `@example/payments`]
