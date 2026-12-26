---
name: dependency-w02-r12
description: |
  Provisional Skill: **Prerequisite for Shaped Joint Output**
---

### Provisional Skill: **Prerequisite for Shaped Joint Output**

**Observed Rule**:  
The `shape_joint` operation requires the `activate_joint` output to be completed prior to execution. This is inferred from the failure of step 4 (`shape_joint`) due to a "missing_processing_prerequisite" error, despite having `form_core`, `calibrate_bench`, and `treat_core` outputs available. The absence of `output:activate_joint` in available outputs at the time of the failed `shape_joint` call suggests it is a required input.

**Applicability**:  
This rule applies to this instance’s target of producing `output:shape_joint`. The evidence establishes that `activate_joint` must precede `shape_joint` in this context. However, this does not rule out other potential prerequisites (e.g., `tune_unit`, `assemble_unit`) that might also be required in other configurations.

**Unresolved Cases**:  
- Whether `activate_joint` is universally required for `shape_joint` across all scenarios (this instance alone does not confirm an "always" rule).  
- Whether other operations (e.g., `tune_unit`, `package_unit`) might also be prerequisites in different contexts.  

**Alternative Explanations Preserved**:  
The failure could theoretically stem from an untested dependency (e.g., insufficient work units, incorrect ordering of `calibrate_bench` and `form_core`), but the observed step sequence and error message strongly implicate the missing `activate_joint` output as the immediate cause.
