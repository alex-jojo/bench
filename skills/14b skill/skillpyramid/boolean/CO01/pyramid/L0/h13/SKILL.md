---
name: CO-co01-h13
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
For paths containing the `generated` directory (condition c), the correct team is **`@example/sdk-tooling`**, not `@example/quality`. This overrides the `sdk/tests/` prefix (condition b) in this instance.

**Evidence:**  
- Trajectory **H13** shows that a file in `sdk/tests/.../generated/...` was incorrectly labeled `@example/quality`.  
- The presence of `generated` (condition c) in the path implies the file is auto-generated code, which aligns with **`@example/sdk-tooling`** ownership.  

**Unresolved Alternatives:**  
- Other paths with `generated` might still be handled by different teams if other conditions (e.g., `models`) are prioritized.  
- The exact order of conditions (e.g., `generated` vs. `models`) is not fully specified here.  

**Future Guidance:**  
- **Prioritize condition c** (any `generated` directory) for `@example/sdk-tooling`.  
- If `generated` is absent, evaluate `sdk/tests/` (condition b) for `@example/quality`.  
- Avoid assuming `sdk/tests/` always maps to `@example/quality` without checking for `generated`.  

**Example:**  
`sdk/tests/orders/v1/generated/models/dispatch.test.ts` → `@example/sdk-tooling` (due to `generated`).
