---
name: dependency-w10-r15
description: |
  Provisional Skill: **Calibrate Bench Requires Assemble Unit Precedence**
---

### Provisional Skill: **Calibrate Bench Requires Assemble Unit Precedence**

**Observations:**  
- The trajectory attempted `calibrate_bench` after `activate_joint`, `shape_joint`, and `form_core`, but it failed with `missing_processing_prerequisite`.  
- At the time of failure, `assemble_unit` was not among the `available_outputs`, suggesting it was not completed.  
- The `calibrate_bench` tool’s prerequisite likely includes `assemble_unit` (or its dependencies), as no other unmet dependencies were explicitly noted.  

**Supported Rule:**  
To successfully execute `calibrate_bench`, the `assemble_unit` operation must be completed first. This is inferred from the failure to calibrate without it and the absence of other unmet prerequisites in the observed state.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** `calibrate_bench` can be executed without `assemble_unit` in this instance (evidence: failure when `assemble_unit` was uncompleted).  
- **Untested:** Whether other prerequisites (e.g., `tune_unit`, `package_unit`) or alternative sequences might also satisfy `calibrate_bench`’s requirements.  

**Alternative Explanations Preserved:**  
- The failure might stem from an unobserved dependency (e.g., `treat_core` needing prior processing).  
- The `assemble_unit` operation might itself depend on unmet prerequisites not documented here.  

**Applicability:**  
This rule applies to this instance but cannot be generalized without further evidence. Future tasks should verify `assemble_unit` completion before attempting `calibrate_bench`.
