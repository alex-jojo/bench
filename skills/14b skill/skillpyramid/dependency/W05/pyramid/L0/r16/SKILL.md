---
name: dependency-w05-r16
description: |
  Provisional Skill: **Tuning-Station Output Dependency**
---

### Provisional Skill: **Tuning-Station Output Dependency**

**Observed Conditions:**  
The trajectory shows that attempting `tune_unit` failed due to a "missing_processing_prerequisite" after completing `activate_joint`, `calibrate_bench`, and `shape_joint`. The available outputs at failure included `output:form_core`, `output:treat_core`, and others, but `output:assemble_unit` was not present.  

**Supported Rule:**  
To produce `output:tune_unit`, the `assemble_unit` operation must be completed first. This is inferred from the failure to execute `tune_unit` without it, despite other prerequisites (e.g., `shape_joint`) being met.  

**Untested Possibility:**  
Alternative dependencies (e.g., `package_unit` or `treat_core`) might also be required for `tune_unit`, but the evidence does not confirm this.  

**Unresolved Cases:**  
The exact acceptance rules for `tune_unit` are not fully specified. While `assemble_unit` is likely required, the trajectory does not confirm whether other steps (e.g., `calibrate_bench`) are also mandatory or redundant.  

**Preserved Alternatives:**  
The failure does not rule out scenarios where `tune_unit` could succeed with different prior operations (e.g., skipping `calibrate_bench` if not required). However, the current data establishes `assemble_unit` as a critical missing step.  

**Actionable Insight:**  
Always verify that `assemble_unit` is completed before invoking `tune_unit` for this target.
