---
name: dependency-w06-r14
description: |
  Provisional Skill: Assembly-Station Prerequisites
---

### Provisional Skill: Assembly-Station Prerequisites

**Observed Conditions:**  
- The `assemble_unit` tool failed with a "missing_processing_prerequisite" error after `form_core` was executed.  
- At the time of the failed `assemble_unit` call, available outputs included `output:activate_joint`, `output:form_core`, and `output:treat_core`.  
- No evidence of prior `calibrate_bench`, `tune_unit`, or `package_unit` execution was present in the trajectory.  

**Supported Rules:**  
1. **`assemble_unit` requires prerequisites not explicitly listed in starting_stock** (e.g., `calibrate_bench`, `tune_unit`, or `package_unit`).  
2. **`form_core` alone is insufficient** to satisfy `assemble_unit`’s input requirements.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `calibrate_bench` (fixture calibration) is a mandatory prerequisite for `assemble_unit`.  
- **Ruled Out:** The assumption that `assemble_unit` can be executed with only `output:activate_joint`, `output:form_core`, and `output:treat_core` (as this triggered irreversible failure).  

**Alternative Explanations Preserved:**  
- Missing inputs could involve other untested tools (e.g., `tune_unit` or `package_unit`).  
- The `form_core` step might have been redundant if `output:treat_core` already satisfied `assemble_unit`’s requirements.  

**Actionable Insight:**  
To fulfill `assemble_unit`, verify all implicit prerequisites (e.g., `calibrate_bench`) before execution. Reordering steps to prioritize calibration or tuning may resolve the missing prerequisite error.
