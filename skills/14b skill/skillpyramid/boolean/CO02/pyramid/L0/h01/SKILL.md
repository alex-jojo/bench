---
name: CO-co02-h01
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path includes the directory component `models` (condition **e**), it is assigned to `@example/sdk-tooling`, **regardless of** whether the path starts with `sdk/src/payments/` (condition **a**). This overrides the initial assumption that `payments` directories map to `@example/payments`.

**Supporting Evidence:**  
- **Trajectory H01** shows a file in `sdk/src/payments/v2/custom/models/refund.ts` was incorrectly labeled `@example/payments`. The presence of `models` in the path (condition **e**) indicates the correct label is `@example/sdk-tooling`.

**Unresolved Alternatives:**  
- The rule for `models` (condition **e**) may also apply to files in `sdk/tests/` or other directories.  
- No evidence yet confirms whether `v2` (condition **d**) alone affects team assignment.  

**Instance-Specific Guidance:**  
Prioritize **condition e** (presence of `models` in any directory) over **condition a** (paths starting with `sdk/src/payments/`). If `models` is present, assign to `@example/sdk-tooling`. Otherwise, follow the default or other conditions.
