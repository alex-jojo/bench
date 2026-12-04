---
name: dependency-w09-r13
description: |
  Provisional Skill: Assemble-Unit Prerequisite Dependency
---

### Provisional Skill: Assemble-Unit Prerequisite Dependency

**Observed Conditions:**  
The attempt to execute `assemble_unit` failed with an irreversible "missing_processing_prerequisite" error, despite prior completion of `activate_joint`, `shape_joint`, `calibrate_bench`, and `treat_core`. The workpiece was scrapped, and the episode ended prematurely.  

**Supported Rules:**  
- The `assemble_unit` operation requires unmet prerequisites not satisfied by the available outputs (`output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:treat_core`).  
- Independent operations like `treat_core` may have succeeded without dependencies, but `assemble_unit` depends on untested prerequisites (e.g., `form_core`, `tune_unit`, or other unobserved inputs).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** The `assemble_unit` might require `form_core` (core-forming) or `tune_unit` (tuning station output), which were not executed in this trajectory.  
- **Ruled Out:** The failure was not caused by overuse of work units or repeated operations (resources were sufficient, and no prior steps were repeated).  

**Alternative Explanations Preserved:**  
- The `assemble_unit` might require a specific combination of outputs (e.g., `form_core` + `treat_core` + `calibrate_bench`) not explicitly tested here.  
- The `treat_core` step may have implicitly required `form_core`, but its success suggests this dependency was not enforced in this instance.  

**Actionable Insight:**  
To fulfill the `assemble_unit` target, ensure prerequisites like `form_core` or `tune_unit` are completed before attempting assembly, based on the observed failure mode.
