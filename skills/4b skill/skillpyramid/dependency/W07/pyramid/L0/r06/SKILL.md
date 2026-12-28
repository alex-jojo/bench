---
name: dependency-w07-r06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The calibrated fixture output is achieved by first shaping the joint (`shape_joint`), then assembling the unit (`assemble_unit`), followed by calibrating the bench (`calibrate_bench`). This sequence ensures all required outputs (`output:activate_joint`, `output:form_core`, `output:treat_core`) are available to enable the final calibration.  

**Observed Rules:**  
- **Calibration dependency:** `calibrate_bench` requires the presence of `output:activate_joint`, `output:form_core`, and `output:treat_core` (all pre-supplied in starting stock).  
- **Sequential processing:** `assemble_unit` and `shape_joint` must complete before `calibrate_bench` to provide necessary inputs.  
- **Submission rule:** `finish_work_order` is triggered when all required outputs (including `output:calibrate_bench`) are available.  

**Untested Possibility:**  
Could `calibrate_bench` be performed before `assemble_unit` or `shape_joint`? The trajectory assumes dependency on pre-existing outputs, but alternative sequences might also work if the calibration tool’s requirements are met independently.  

**Evidence Rules Out:**  
- Repeating completed operations (e.g., `shape_joint` after `calibrate_bench`) would scrap the workpiece.  
- Missing prerequisites (e.g., `output:activate_joint` during calibration) would fail the calibration step.  

**Unresolved Case:**  
The order of `assemble_unit` and `shape_joint` relative to calibration is not definitively proven. While the trajectory’s sequence works, alternative orders might also satisfy dependencies if the calibration tool’s inputs are sufficiently prepped.
