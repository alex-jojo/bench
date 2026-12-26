---
name: dependency-w08-r04
description: |
  Provisional Skill: Shaped Joint Output Production
---

### Provisional Skill: Shaped Joint Output Production

**Observed Rule:**  
When the target is to produce `output:shape_joint` and the starting stock includes `output:activate_joint`, the required operation is to execute `shape_joint` directly. This was confirmed in the trajectory where `shape_joint` was called once, succeeded by inspection, and followed by submission via `finish_work_order` to meet the target.

**Applicability:**  
This rule applies when:  
- The workpiece already contains `output:activate_joint` (as per starting_stock).  
- No additional prerequisites (e.g., calibration, core treatment) are required for `shape_joint` in this instance.  

**Unresolved Cases:**  
- **Untested Possibility:** The trajectory does not confirm whether `shape_joint` requires prior steps like `calibrate_bench` or `treat_core` in other scenarios.  
- **Evidence-Ruled-Out Case:** The trajectory explicitly shows that `assemble_unit`, `package_unit`, and `tune_unit` were not needed here, as their outputs were not part of the acceptance rule for `output:shape_joint`.  

**Alternative Explanations Preserved:**  
- The success here might depend on the specific configuration of this work order (e.g., `output:activate_joint` being pre-supplied). Other instances might require additional steps if `output:activate_joint` is not pre-present or if the acceptance rule changes.  

**Note:** A single trajectory cannot establish universal dependencies. This skill is provisional and context-specific to the observed conditions.
