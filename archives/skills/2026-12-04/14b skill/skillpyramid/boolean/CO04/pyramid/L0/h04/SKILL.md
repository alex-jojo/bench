---
name: CO-co04-h04
description: |
  **Skill:**
---

**Skill:**  
If the path contains `generated`, `v2`, or `models` at any depth (conditions c, d, or e), assign to `@example/sdk-tooling`. This overrides conditions a and b, which are not met in this case. The incorrect submission of `@example/quality` suggests that generated code paths map to tooling, not quality.  

**Observations:**  
- Trajectory H04 confirms that paths with `generated`, `v2`, and `models` (e.g., `sdk/src/orders/v2/generated/models/dispatch.ts`) map to `@example/sdk-tooling`, not `@example/quality`.  
- Conditions a and b are irrelevant here due to the presence of `v2`, `generated`, and `models`.  

**Unresolved Alternatives:**  
- No evidence yet links `@example/core` to paths with `generated`/`v2`/`models`.  
- Future cases must clarify if `@example/core` applies to non-generated code or other patterns.  

**Instance-Specific Guidance:**  
Prioritize conditions c, d, or e (presence of `generated`, `v2`, or `models`) for `@example/sdk-tooling`. Avoid assuming `@example/quality` for generated code paths.
