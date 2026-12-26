---
name: dependency-w05-r11
description: |
  Provisional Skill: Form Core Prerequisites
---

### Provisional Skill: Form Core Prerequisites

**Observed Conditions & Rules:**  
The trajectory establishes that attempting to run `form_core` without completing required prerequisites results in irreversible failure (`candidate_void`). Specifically, after shaping the joint (`shape_joint`) and inspecting the available outputs (`output:activate_joint`, `output:shape_joint`), the `form_core` operation failed due to a "missing_processing_prerequisite." This indicates that `form_core` requires additional inputs or prior steps not satisfied by the current available outputs.

**Evidence Rules Out:**  
- The assumption that `form_core` can be executed solely with `output:activate_joint` and `output:shape_joint` is invalid. These outputs were present but insufficient for `form_core`.

**Untested Possibilities:**  
- The missing prerequisite might involve a calibration step (e.g., `calibrate_bench`) or another unexecuted processing tool not yet observed in this trajectory.  
- Alternative dependencies (e.g., `treat_core` or `assemble_unit`) could be required but remain unverified due to incomplete execution.

**Applicability:**  
This rule applies to any task requiring `form_core`: ensure all prerequisites (e.g., calibration, untreated core, or other unobserved steps) are completed before attempting `form_core`.  

**Unresolved Cases:**  
The exact missing input(s) for `form_core` are not identified here. Further testing is needed to confirm dependencies beyond the observed `output:activate_joint` and `output:shape_joint`.
