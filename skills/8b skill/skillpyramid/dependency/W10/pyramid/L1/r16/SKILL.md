---
name: dependency-w10-r16
description: |
  Ensures calibrated fixture is available before tuning
---

### Provisional Skill: Calibration as a Prerequisite for Tuning

**Supported Rules:**  
To produce the tuning-station output (`output:tune_unit`), the calibrated fixture (`output:calibrate_bench`) must be completed prior to running the tuning station. This is inferred from the failure of the `tune_unit` step in the trajectory, which was triggered by a missing prerequisite.  

**Applicability:**  
This rule applies to work orders targeting `output:tune_unit` where the `calibrate_bench` output is not already present in the starting stock. The calibration step is necessary to ensure the tuning process meets acceptance criteria.  

**Workflow:**  
1. Check if `calibrate_bench` is present in starting_stock or available_outputs.  
2. [reuse skill: execute-tool-directly | when: calibrate_bench prerequisite is present | provides: direct calibration execution]  
3. If `calibrate_bench` is missing, trigger calibration tool execution.  
4. Verify `calibrate_bench` is available in available_outputs before proceeding to `tune_unit`.  

**Verification:**  
Confirm `calibrate_bench` appears in available_outputs after calibration execution.  

**Constraints / Guardrails:**  
- Only valid if `calibrate_bench` is a required prerequisite for `tune_unit`.  
- Cannot override other dependency rules for `tune_unit`.  

**Output:**  
Ensures `calibrate_bench` is available for subsequent `tune_unit` processing.
