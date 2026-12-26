---
name: dependency-w10-r11
description: |
  Provisional Skill: **Calibrate Fixture Before Core Formation**
---

### Provisional Skill: **Calibrate Fixture Before Core Formation**

**Observations Establish:**  
The trajectory shows that attempting to run `form_core` without prior calibration resulted in a `missing_processing_prerequisite` error, scrapping the workpiece. The starting stock included `output:activate_joint` but no evidence of `calibrate_bench` being executed. This suggests that `form_core` depends on a calibrated fixture (output of `calibrate_bench`) as an unmet prerequisite.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The failure of `form_core` when `calibrate_bench` was not executed implies that calibration is a required input for core formation.  
- **Untested:** Alternative prerequisites (e.g., `treat_core`, `assemble_unit`) are not confirmed as dependencies here, as their absence was not explicitly observed in this trajectory.  

**Limitations:**  
This single example cannot confirm that calibration is *always* required for `form_core` or rule out other potential prerequisites. Further testing would be needed to validate this dependency conclusively.  

**Preserved Explanations:**  
- The workpiece might have required additional steps (e.g., `treat_core`) not observed here.  
- The `calibrate_bench` requirement could be specific to this instance or the target output.  

**Actionable Rule (Provisional):**  
To produce `output:form_core`, ensure `calibrate_bench` is completed before attempting core formation. Verify this dependency with further testing.
