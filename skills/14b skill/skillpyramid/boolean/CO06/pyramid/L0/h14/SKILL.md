---
name: CO-co06-h14
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
If a file's path contains a directory component of `v2` (d) or `models` (e), the team is `@example/quality`, regardless of whether it falls under `payments` (a). This overrides the `payments` condition (a) when both are true.

**Evidence:**  
- Trajectory H14: Path `sdk/src/payments/v2/custom/models/refund.py` satisfies **d** (contains `v2`) and **e** (contains `models`). Despite **a** (payments), the correct label was `@example/quality`.

**Unresolved Alternatives:**  
- It is unclear whether **c** (generated) alone would trigger `@example/quality` or if **d** and **e** are sufficient.  
- No evidence confirms whether **b** (sdk/tests/) or **f** (filename ends in `.py`) influence the label.  

**Instance-Specific Guidance:**  
Prioritize **d** or **e** (v2/models) over **a** (payments) when determining the team. Default to `@example/core` if none of the conditions apply.
