---
name: CO-co01-h04
description: |
  Provisional Skill for Path Labeling
---

```markdown
### Provisional Skill for Path Labeling

**Observation**:  
For the path `sdk/src/orders/v2/generated/models/dispatch.ts`, the presence of `v2`, `generated`, and `models` directories (facts **d**, **c**, and **e**) triggered the third condition (c OR d OR e), which maps to `@example/sdk-tooling`. The incorrect submission of `@example/core` was ruled out by feedback, confirming that the correct label is `@example/sdk-tooling` when any of **c**, **d**, or **e** are true.

**Rule**:  
If a path contains **any** of the directories `generated`, `v2`, or `models` (facts **c**, **d**, or **e**), assign `@example/sdk-tooling`.  
Otherwise, check:  
- If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (fact **a**), assign `@example/payments`.  
- If the path starts with `sdk/tests/` (fact **b**), assign `@example/quality`.  
- Default to `@example/core`.

**Unresolved Alternatives**:  
- The exact order of conditions (a, b, c/d/e) is inferred from feedback.  
- No evidence yet confirms whether `@example/quality` (b) or `@example/core` (default) applies to non-`payments` paths without **c**, **d**, or **e**.  
- Trajectory ID **H04** supports the rule for **c/d/e → sdk-tooling**.  
```
