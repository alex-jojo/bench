---
name: dependency-w12-r16
description: |
  Provisional Skill: Packaging-Station Output Dependency
---

### Provisional Skill: Packaging-Station Output Dependency

**Observed Rule**:  
To produce `output:package_unit`, the workpiece must have completed `output:assemble_unit` and `output:form_core` (as inferred from the failure at step 4, where `package_unit` was attempted without `assemble_unit` in available outputs). The trajectory confirms that `form_core` was completed, but `assemble_unit` was never executed, leading to a missing prerequisite for packaging.

**Applicability**:  
This rule applies when the target is `output:package_unit` and the starting_stock lacks `output:assemble_unit`. The evidence rules out completing `package_unit` without first assembling the unit. However, alternative explanations (e.g., `assemble_unit` being redundant or `form_core` being sufficient) remain unresolved due to limited data.

**Untested Possibility**:  
Whether `output:calibrate_bench` or `output:tune_unit` could substitute for `assemble_unit` in this context. The trajectory does not confirm or refute this.  

**Actionable Insight**:  
Always verify that `output:assemble_unit` is present before invoking `package_unit`, as its absence definitively scraps the workpiece in this instance.
