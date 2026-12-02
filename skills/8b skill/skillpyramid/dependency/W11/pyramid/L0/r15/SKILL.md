---
name: dependency-w11-r15
description: |
  Skill: Tuning-Station Output Requires Shape_Joint Before Assemble_Unit
---

### Skill: Tuning-Station Output Requires Shape_Joint Before Assemble_Unit

**Supported Rules:**  
- **Dependency Order:** The `tune_unit` tool requires the `shape_joint` output to be completed **before** the `assemble_unit` output. This is inferred from the failure of the `tune_unit` step after both `assemble_unit` and `shape_joint` were completed in the trajectory.  
- **Prerequisite Completion:** The `tune_unit` tool requires the `assemble_unit` and `shape_joint` outputs to be available, but the order of their completion affects the success of the tool.  

**Observations Establish:**  
- The trajectory failed at the `tune_unit` step with a `missing_processing_prerequisite` error, despite having completed `assemble_unit` (step 4) and `shape_joint` (step 5).  
- The `assemble_unit` and `shape_joint` outputs were both available at the time of the failed `tune_unit` attempt.  

**Untested Possibility:**  
- The `tune_unit` might require additional outputs (e.g., `activate_joint`, `form_core`, or `treat_core`) not explicitly mentioned in the tool's description. This remains untested as the failure was attributed to dependency order rather than missing inputs.  

**Evidence Rules Out:**  
- The `tune_unit` does not require any outputs beyond `assemble_unit` and `shape_joint`, as those were present but the order of completion was incorrect.  

**Preserved Alternative Explanations:**  
- The `tune_unit` could require a different combination of outputs (e.g., `form_core` or `treat_core`), but this is not ruled out by the current evidence.  
- The failure might be due to a system-specific rule (e.g., `assemble_unit` must be completed after `shape_joint`), which aligns with the observed dependency order.  

**Applicability:**  
This skill applies to work orders requiring the `tune_unit` output, where the `shape_joint` and `assemble_unit` steps must be ordered correctly.
