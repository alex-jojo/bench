---
name: dependency-w04-r15
description: |
  Provisional Skill: **Tuning-Station Dependency on Calibration**
---

### Provisional Skill: **Tuning-Station Dependency on Calibration**

**Observed Conditions:**  
The work order failed at `tune_unit` due to a "missing_processing_prerequisite." The trajectory shows that `calibrate_bench` (fixture calibration) was never executed, and its output (`output:calibrate_bench`) was absent from available_outputs at the time of the failed `tune_unit` call. The starting_stock included `output:treat_core`, but no other calibration or assembly prerequisites were explicitly confirmed.

**Supported Rules:**  
- The `tune_unit` operation **requires** `output:calibrate_bench` as a prerequisite (inferred from the failure to complete `tune_unit` without it).  
- `calibrate_bench` must be executed **before** `tune_unit` to satisfy its input dependencies.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether other operations (e.g., `package_unit`) or inputs (e.g., `output:assemble_unit`) are also required for `tune_unit`.  
- **Ruled Out:** The assumption that `tune_unit` could proceed without `calibrate_bench` (confirmed by the irreversible failure when attempting it).  

**Alternative Explanations:**  
The failure could stem from unobserved dependencies (e.g., missing `output:package_unit` or incorrect sequencing of `assemble_unit`). However, the absence of `output:calibrate_bench` is the **only confirmed missing prerequisite** in the observed steps.  

**Actionable Insight:**  
To produce `output:tune_unit`, ensure `calibrate_bench` is completed first. Reordering steps to include `calibrate_bench` before `tune_unit` may resolve the prerequisite error.

[reuse skill: core-processing | when: core-forming and treatment required | provides: output:form_core, output:treat_core]
