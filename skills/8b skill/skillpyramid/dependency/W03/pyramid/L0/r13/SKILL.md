---
name: dependency-w03-r13
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency

**Supported Rules:**  
To produce `output:assemble_unit`, the **formed core (`output:form_core`)** must be completed prior to attempting assembly. This is inferred from the failure of `assemble_unit` in the trajectory, which occurred despite the presence of other outputs like `shape_joint`, `calibrate_bench`, and `treat_core`. The absence of `form_core` in the available outputs at the time of the failed attempt directly correlates with the prerequisite failure.

**Applicability:**  
This rule applies to work orders targeting `output:assemble_unit` where the acceptance rule explicitly requires `output:form_core` as an input. It is **not** universally applicable to all assembly tasks, as the trajectory does not confirm whether other configurations (e.g., alternative input combinations) could succeed.

**Unresolved Cases:**  
- The trajectory does not confirm whether `form_core` is a **necessary** input for `assemble_unit` in all contexts or if other outputs (e.g., `treat_core`) could substitute it.  
- The failure could also stem from unobserved dependencies (e.g., `form_core` requiring additional preprocessing not tracked in the steps).  

**Observations:**  
- The failed `assemble_unit` step occurred after `treat_core` (not `form_core`) was completed, establishing that `form_core` was unprocessed.  
- No prior steps in the trajectory included `form_core`, ruling out its completion in this instance.  

**Alternative Explanations:**  
- The `assemble_unit` tool might require a different combination of outputs (e.g., `tune_unit` or `package_unit`), though the evidence does not support this.  
- The failure could be due to resource constraints (e.g., insufficient work units), but the terminal cause explicitly cites a missing prerequisite.  

**Caveats:**  
A single failure does not confirm an "always" rule. Further testing is required to validate whether `form_core` is universally required or context-specific.
