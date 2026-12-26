---
name: CO-co04-h18
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
If a file path includes `v2` and `models` components (facts **d** and **e**), it is **not** owned by `@example/quality`. The incorrect submission for trajectory **H18** (path: `sdk/src/orders/v2/custom/models/dispatch.ts`) confirms this, as the label `@example/quality` was ruled out.

**Supported by:**  
- Trajectory **H18** (input path: `sdk/src/orders/v2/custom/models/dispatch.ts`, submitted `@example/quality`, feedback: `correct: false`).

**Unresolved Alternatives:**  
- The correct label for paths with `v2` and `models` could be `@example/sdk-tooling` or `@example/core`, but this instance does not provide enough data to distinguish between them definitively.  
- Paths in `sdk/src/` that do **not** include `payments`, `generated`, `v2`, or `models` may default to `@example/core` unless other conditions apply.  

**Instance-Specific Guidance:**  
Avoid labeling files with `v2` and `models` in their path as `@example/quality`. Further data is needed to determine whether such paths map to `@example/sdk-tooling` or `@example/core`.
