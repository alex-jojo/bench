---
name: CO-co12-h13
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
When a file path contains the directory component `v2` (fact **d**), the team owning the file is **@example/sdk-tooling**. This is supported by the trajectory `H13`, where the path `sdk/src/orders/v2/...` included `v2` and the incorrect submission of `@example/payments` was ruled out. The presence of `v2` directly maps to `@example/sdk-tooling` in this context.

**Unresolved Alternatives:**  
- Other combinations of facts (e.g., `generated` or `models`) might map to different teams, but no evidence exists for this case.  
- The role of `@example/core` remains untested in this trajectory.  

**Instance-Specific Guidance:**  
Prioritize fact **d** (`v2` in the path) to assign `@example/sdk-tooling`. Avoid assuming `@example/payments` unless the path explicitly starts with `sdk/src/payments/` or `sdk/tests/payments/`.
