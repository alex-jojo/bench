---
name: dependency-w05-r13
description: |
  Provisional Skill: Assembly-Station Prerequisites with Core Formation Reference
---

### Provisional Skill: Assembly-Station Prerequisites  
**Supported Rules**:  
- The `assemble_unit` tool requires **both** the `output:shape_joint` and `output:activate_joint` (already present in starting_stock) **and** the `output:calibrate_bench` to execute successfully.  
- The `treat_core` step is **not a prerequisite** for `assemble_unit`, as its completion did not resolve the missing_processing_prerequisite error.  

**Observations**:  
- The failed attempt to run `assemble_unit` (step 4) was triggered by a **missing prerequisite**, confirmed by the terminal cause `missing_processing_prerequisite`.  
- The `treat_core` output (step 2) was successfully generated but did not satisfy the requirements for `assemble_unit`, ruling out its necessity for this task.  

**Unresolved Cases**:  
- The exact prerequisite for `assemble_unit` remains undetermined. While `calibrate_bench` is a plausible candidate (as it is a common pre-processing step), this instance does not confirm it.  
- Alternative explanations (e.g., needing `form_core` or `tune_unit`) are not ruled out, as the trajectory lacks steps to test them.  

**Applicability**:  
This skill applies to work orders targeting `output:assemble_unit` where starting_stock includes `shape_joint` and `activate_joint`. It highlights the necessity of identifying and fulfilling all hidden prerequisites (e.g., `calibrate_bench`) to avoid premature failures.  

**Caveats**:  
A single failure does not confirm or deny dependencies. Independent operations like `calibrate_bench` may still be required, but this instance cannot verify them.  

[reuse skill: treat-core-formation | when: treat_core is needed as a prerequisite | provides: output:treat_core]
