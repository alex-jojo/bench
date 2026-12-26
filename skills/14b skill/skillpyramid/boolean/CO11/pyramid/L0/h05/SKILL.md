---
name: CO-co11-h05
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation:**  
When the file path starts with `sdk/tests/`, the team is `@example/quality`. This is supported by trajectory `H05`, where the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly labeled as `@example/quality`.

**Rule:**  
- **If** the path starts with `sdk/tests/` (condition **b**), assign to `@example/quality`.  
- **Else if** the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**), assign to `@example/payments`.  
- **Else if** any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), assign to `@example/sdk-tooling`.  
- **Else**, default to `@example/core`.  

**Unresolved Alternatives:**  
- No other trajectories are provided to confirm or refute the priority of conditions **a**, **c**, **d**, or **e**.  
- The presence of `v2` in `H05` does not override `@example/quality`, suggesting **b** takes precedence over **d**.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (path starts with `sdk/tests/`) over **d** (contains `v2`) for labeling. Use the above hierarchy for future assignments.
