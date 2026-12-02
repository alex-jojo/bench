---
name: dependency-w05-r11
description: |
  Provisional Skill: Calibration Precedes Core Formation
---

### Provisional Skill: Calibration Precedes Core Formation

**Supported Rules:**  
- **Calibrate Bench First:** The `form_core` tool requires the `calibrate_bench` output as a prerequisite.  
- **Shaped Joint Dependency:** The `form_core` tool also requires the `shape_joint` output (already inferred from the trajectory).  
- **Activation Joint Availability:** The `activate_joint` is pre-supplied and does not need additional processing.  

**Applicability:**  
This rule applies to work orders targeting the `output:form_core` deliverable. It ensures that the core-forming process has the necessary calibrated fixture and shaped joint inputs.  

**Unresolved Cases:**  
- The trajectory does not explicitly state the prerequisites for `form_core`, so this skill is inferred from the failure to execute it without prior calibration.  
- Alternative dependencies (e.g., `treat_core`) are not ruled out but are not observed in this instance.  

**Observations:**  
- The failed `form_core` step in the trajectory (`step 4`) was due to a missing prerequisite, likely the `calibrate_bench` output.  
- The `shape_joint` was completed successfully, but `calibrate_bench` was not executed, leaving the core-forming step incomplete.  

**Key Distinction:**  
- **Untested Possibility:** `form_core` might require additional steps beyond `calibrate_bench` and `shape_joint` (e.g., `treat_core`).  
- **Evidence Rules Out:** The failure in the trajectory directly links the missing `calibrate_bench` output to the inability to proceed with `form_core`.  

This skill avoids the terminal error by enforcing the correct order of operations, ensuring prerequisites are met before critical steps.
