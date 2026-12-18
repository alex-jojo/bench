---
name: dependency-w08-r14
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency  
**Supported Rules:**  
- The `assemble_unit` tool requires **both** the `form_core` (produced by `form_core`) and `treat_core` (supplied in starting_stock) to execute successfully.  
- The `assemble_unit` tool must be applied **after** `form_core` is completed, as the trajectory shows `form_core` was performed before the failed attempt.  

**Observations Establish:**  
- The failure in step 4 (`assemble_unit`) was due to a **missing prerequisite**, not the absence of `treat_core` or `form_core` (both were available).  
- The `assemble_unit` tool may depend on an **unobserved input** (e.g., `calibrate_bench` or `shape_joint`), as the trajectory did not include those steps.  

**Unresolved Cases:**  
- The exact prerequisite for `assemble_unit` remains **untested**. While `form_core` and `treat_core` are present, the failure suggests an additional dependency not inferred from the given data.  
- The `calibrate_bench` output (produced by `calibrate_bench`) may be a required input for `assemble_unit`, but this is **not confirmed** in the trajectory.  

**Alternative Explanations:**  
- The failure could stem from a **resource constraint** (e.g., insufficient work units) or an **order dependency** (e.g., `assemble_unit` must follow `calibrate_bench`).  
- The `assemble_unit` tool might require **both** `form_core` and `shape_joint`, but `shape_joint` was not performed in the trajectory.  

**Applicability:**  
This skill applies to workflows requiring `assemble_unit` where `form_core` and `treat_core` are available. However, additional steps (e.g., `calibrate_bench`) may be necessary, depending on the instance’s unobserved rules.
