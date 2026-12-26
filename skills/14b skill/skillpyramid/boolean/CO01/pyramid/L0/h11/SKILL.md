---
name: CO-co01-h11
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Rule:**  
If the path contains both `v2` and `models` directories at any depth, assign to `@example/core`. If not, check if the path starts with `sdk/src/payments` or `sdk/tests/payments` (assign to `@example/payments`). If there's a `generated` directory, assign to `@example/quality`. Otherwise, default to `@example/sdk-tooling`.

**Supporting Evidence:**  
- Trajectory `H11` shows the path `sdk/src/orders/v2/custom/models/dispatch.ts` contains `v2` and `models` directories, which would trigger the `@example/core` label. The incorrect submission of `@example/sdk-tooling` confirms this rule.

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether `v2` and `models` are checked before `generated` or `payments`) is not fully tested in this trajectory.  
- The role of `filename` (e.g., `.ts` vs. `.py`) in the conditions remains unexplored here.  

**Instance-Specific Guidance:**  
Prioritize checking for `v2` and `models` directories first. If they are present, assign to `@example/core`. Otherwise, follow the fallback logic.
