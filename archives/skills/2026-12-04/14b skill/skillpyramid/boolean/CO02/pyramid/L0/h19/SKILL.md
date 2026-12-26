---
name: CO-co02-h19
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
When a file path contains a `models` directory component (fact **e**) and does **not** meet the earlier conditions (e.g., no `payments` directory after `sdk/src/` or `sdk/tests/` (fact **a**), and not starting with `sdk/tests/` (fact **b**)), the correct team is **`@example/core`**, not `@example/sdk-tooling`.

**Supporting Evidence:**  
- **Trajectory H19** shows that a path with `models` (fact **e**) and no `payments` or `tests` prefix was incorrectly labeled as `@example/sdk-tooling`.  
- The feedback indicates `@example/sdk-tooling` is invalid for this case, ruling it out as the correct team.  
- The presence of `models` (fact **e**) likely maps to **`@example/core`** as a fallback when other conditions (a, b) are unmet.  

**Unresolved Alternatives:**  
- No explicit rule yet ties `models` to `@example/core` definitively. Other conditions (e.g., `v2` or `generated`) could also map to `@example/sdk-tooling`, but this case clarifies that `models` alone does not.  
- Further examples are needed to confirm whether `models` consistently maps to `@example/core` or if other factors (e.g., filename type, deeper directory structure) influence the outcome.  

**Instance-Specific Guidance:**  
For paths containing `models` (fact **e**) and not meeting **a** or **b**, assign **`@example/core`** unless additional conditions (e.g., `generated`, `v2`) override it.
