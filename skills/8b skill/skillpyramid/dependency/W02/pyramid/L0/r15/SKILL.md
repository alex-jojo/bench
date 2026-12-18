---
name: dependency-w02-r15
description: |
  Provisional Skill: **Calibration as a Prerequisite for Assembly**
---

### Provisional Skill: **Calibration as a Prerequisite for Assembly**

**Supported Rules:**  
- The `assemble_unit` tool requires the `calibrate_bench` output (`output:calibrate_bench`) as a prerequisite.  
- The `assemble_unit` tool cannot be executed successfully without all its required inputs, including the calibrated fixture.  

**Applicability:**  
This rule applies to work orders targeting `output:assemble_unit` where the starting stock does not include `output:calibrate_bench`. It is critical to perform `calibrate_bench` before initiating `assemble_unit` to avoid failure.  

**Observed Evidence:**  
- In the failed trajectory, `assemble_unit` was attempted without completing `calibrate_bench`, leading to a `missing_processing_prerequisite` error.  
- The available outputs before the failed step included `output:activate_joint`, `shape_joint`, `form_core`, and `treat_core`, but not `calibrate_bench`.  

**Unresolved Cases:**  
- The exact inputs for `assemble_unit` are not explicitly listed in the tool description, leaving alternative possibilities (e.g., other unobserved dependencies).  
- The role of `output:activate_joint` in the assembly process remains ambiguous, as it was present in the starting stock but not explicitly tied to `assemble_unit`'s requirements.  

**Untested Possibility:**  
- The `assemble_unit` might require additional outputs beyond `calibrate_bench` (e.g., `tune_unit` or `package_unit`), though the evidence rules out these steps being critical in this case.  

**Conclusion:**  
The trajectory demonstrates that omitting `calibrate_bench` causes failure, confirming its necessity. However, the full dependency graph for `assemble_unit` remains partially unresolved.
