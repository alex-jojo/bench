---
name: dependency-w03-r12
description: |
  Provisional Skill: `shape_joint_requires_activate_joint`
---

### Provisional Skill: `shape_joint_requires_activate_joint`

**Supported Rules:**  
- The `shape_joint` tool requires the `activate_joint` output as a prerequisite to execute successfully.  
- The `shape_joint` tool's acceptance rule includes `activate_joint` as an implicit dependency, even though it is not explicitly stated in the tool's description.  

**Applicability:**  
This rule applies to work orders targeting the `output:shape_joint` deliverable. It is necessary to perform `activate_joint` before invoking `shape_joint` to avoid a `missing_processing_prerequisite` failure.  

**Unresolved Cases:**  
- The evidence does not confirm whether `activate_joint` is the sole missing prerequisite or if additional steps (e.g., `form_core`, `tune_unit`) are also required.  
- The failure in the trajectory could also stem from unobserved dependencies (e.g., resource constraints or sequencing rules not captured in the tool descriptions).  

**Observed Steps:**  
- The trajectory failed at `shape_joint` (step 5) despite completing `treat_core`, `calibrate_bench`, `tune_unit`, and `form_core`.  
- The `shape_joint` tool’s failure was explicitly attributed to a `missing_processing_prerequisite`, ruling out resource exhaustion or tool malfunctions.  

**Alternative Explanations:**  
- The `shape_joint` tool might require multiple prerequisites (e.g., `activate_joint` and `form_core`), but the evidence only confirms `activate_joint` as a critical missing step.  
- The `form_core` output might be incompatible with `shape_joint` without additional processing (e.g., `treat_core` or `tune_unit`).  

**Caveats:**  
- A single failure does not establish an "always" rule; further testing is required to validate `activate_joint` as a universal prerequisite.  
- The `shape_joint` tool’s description does not explicitly list dependencies, so this skill is inferred from the observed failure.
