---
name: dependency-w10-r15
description: |
  Provisional Skill: Calibrate Bench Prerequisite Dependency
---

### Provisional Skill: Calibrate Bench Prerequisite Dependency

**Supported Rules:**  
- `calibrate_bench` requires the `assemble_unit` output as a prerequisite.  
- The `assemble_unit` output must be generated before `calibrate_bench` can be executed.  

**Applicability:**  
This rule applies to work orders targeting `output:calibrate_bench` where the starting stock does not include `assemble_unit`. The failure in the trajectory (step 4) confirms that missing `assemble_unit` causes `calibrate_bench` to fail with a `missing_processing_prerequisite` error.  

**Unresolved Cases:**  
- The trajectory does not explicitly state whether `assemble_unit` is a required input for `calibrate_bench`. This dependency is inferred from the failure, but alternative explanations (e.g., missing `form_core` or `treat_core`) could also be valid.  
- The starting stock includes `treat_core`, but `calibrate_bench` may require additional unlisted inputs (e.g., `form_core` or `shape_joint`).  

**Observations:**  
- The trajectory successfully generated `form_core`, `shape_joint`, and `treat_core` but failed to process `assemble_unit`.  
- The failure of `calibrate_bench` in step 4 rules out the possibility that it can be executed without `assemble_unit`.  
- The starting stock included `treat_core`, but this alone was insufficient to satisfy `calibrate_bench`'s prerequisites.  

**Alternative Explanations:**  
- `calibrate_bench` might require multiple outputs (e.g., `assemble_unit`, `form_core`, and `treat_core`) simultaneously.  
- The order of processing (e.g., `assemble_unit` must precede `calibrate_bench`) could be critical, even if `assemble_unit` is not explicitly listed as an input.  

**Key Takeaway:**  
The failure demonstrates that `calibrate_bench` cannot be executed without its prerequisites, but the exact requirements remain partially unobserved. Future tasks should verify whether `assemble_unit` or other outputs are mandatory for `calibrate_bench`.

[reuse skill: direct-tool-application | when: assemble_unit is available in starting_stock | provides: direct tool execution for calibrate_bench]
