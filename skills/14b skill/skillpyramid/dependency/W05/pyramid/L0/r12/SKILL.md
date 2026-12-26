---
name: dependency-w05-r12
description: |
  Provisional Skill: **Activate Joint Before Shaping**
---

### Provisional Skill: **Activate Joint Before Shaping**

**Supported Rules:**  
- To produce the `output:shape_joint`, the `activate_joint` operation must be completed before `shape_joint` is executed.  
- The `shape_joint` tool requires the `output:activate_joint` as a prerequisite, which was missing in the failed trajectory (R12).  

**Applicability:**  
- This rule applies when the target is `output:shape_joint` and the starting stock includes `output:treat_core` (as in R12).  
- The `calibrate_bench` and `form_core` steps are not prerequisites for `shape_joint` but may be required for other deliverables.  

**Unresolved Cases:**  
- Alternative dependencies (e.g., `assemble_unit` or `tune_unit`) are untested and could potentially be prerequisites for `shape_joint` in other configurations.  
- The evidence rules out the possibility of skipping `activate_joint`, but does not confirm whether `calibrate_bench` or `treat_core` are strictly required for `shape_joint`.  

**Observations from R12:**  
- Attempting `shape_joint` without `activate_joint` caused irreversible failure (`candidate_void`).  
- `form_core` and `calibrate_bench` were completed but did not satisfy the missing prerequisite for `shape_joint`.  

**Preserved Explanations:**  
- The failure in R12 establishes that `activate_joint` is necessary for `shape_joint`, but does not confirm whether other steps (e.g., `assemble_unit`) are also required.  
- A single example cannot establish an "always" rule; further testing is needed to validate dependencies in other contexts.
