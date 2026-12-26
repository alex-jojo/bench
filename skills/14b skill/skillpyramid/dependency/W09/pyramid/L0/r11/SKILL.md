---
name: dependency-w09-r11
description: |
  Provisional Skill: Core Formation Prerequisites
---

### Provisional Skill: Core Formation Prerequisites

**Observations:**  
The trajectory shows that attempting `form_core` failed with a "missing_processing_prerequisite" error after completing `shape_joint` and `calibrate_bench`. The starting stock included `output:activate_joint`, but no `output:treat_core` was produced before `form_core` was attempted. This suggests that `treat_core` is a required prerequisite for `form_core`.

**Supported Rules:**  
- To produce `output:form_core`, the `treat_core` operation must be completed first.  
- Independent operations like `shape_joint` and `calibrate_bench` are not required for the target `output:form_core` and may be unnecessary for this task.

**Unresolved Cases:**  
- The exact dependency structure between `treat_core` and `form_core` is inferred from the failure, but the system does not explicitly state this requirement in the tool definitions.  
- Alternative explanations (e.g., missing inputs like `output:activate_joint` for `form_core`) are not ruled out by the evidence but are inconsistent with the observed failure mode.

**Preserved Alternatives:**  
- Other prerequisites (e.g., `calibrate_bench`) might be required in different contexts, but they were not critical here.  
- The failure could theoretically stem from a missing input to `form_core` (not explicitly tested).  

**Actionable Insight:**  
For future tasks targeting `output:form_core`, prioritize `treat_core` before `form_core`. Avoid non-essential steps like `shape_joint` unless required by the target product’s acceptance rules.
