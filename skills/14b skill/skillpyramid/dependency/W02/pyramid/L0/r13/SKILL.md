---
name: dependency-w02-r13
description: |
  Provisional Skill: Assembly-Station Prerequisites
---

### Provisional Skill: Assembly-Station Prerequisites

**Observed Conditions:**  
The trajectory shows that attempting `assemble_unit` failed due to a "missing_processing_prerequisite" after completing `activate_joint`, `shape_joint`, `calibrate_bench`, and `treat_core`. The workpiece had outputs: `output:activate_joint`, `output:calibrate_bench`, `output:shape_joint`, and `output:treat_core` available at the time of failure. This establishes that these outputs alone were insufficient for `assemble_unit`.

**Supported Rules:**  
- `assemble_unit` requires all its inputs to be present before execution.  
- The failure indicates at least one required input for `assemble_unit` was not generated in this sequence.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The current set of steps (activating/joint-shaping/calibrating/treating) is **not sufficient** to fulfill `assemble_unit`'s prerequisites.  
- **Untested:** Whether other processing steps (e.g., `form_core`, `tune_unit`, or `package_unit`) or a different order of operations could provide the missing input(s) for `assemble_unit`.  

**Alternative Explanations Preserved:**  
- The missing prerequisite could be an untested output (e.g., `output:form_core` or `output:tune_unit`).  
- The required input might depend on a specific sequence or combination of prior steps not attempted here.  

**Applicability:**  
This rule applies to any task requiring `assemble_unit`, but further evidence is needed to confirm which specific inputs are required.
