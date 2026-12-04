---
name: CO-co12-h14
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
When a file path includes `v2` (condition **d**) **and** is under `sdk/src/` (not `sdk/tests/`), the team is **not** `@example/payments` but likely `@example/sdk-tooling`. This overrides the default assumption from condition **a** (payment module).

**Supporting Trajectory:**  
- **H14** shows that even though the path starts with `sdk/src/payments/` (satisfying **a**), the presence of `v2` (satisfying **d**) invalidates the `@example/payments` label. The correct team must be determined by a higher-priority condition involving **d**.

**Unresolved Alternatives:**  
- It is unclear whether `v2` alone is sufficient to trigger `@example/sdk-tooling` or if additional conditions (e.g., file type `.ts`, nested directories like `codecs`) are required.  
- No evidence yet confirms if `v2` in `sdk/tests/` would map to a different team.

**Instance-Specific Guidance:**  
- **Prioritize condition d** (presence of `v2`) over **a** (payment module) when evaluating paths under `sdk/src/`.  
- If `v2` is present, default to `@example/sdk-tooling` unless another condition explicitly overrides it.
