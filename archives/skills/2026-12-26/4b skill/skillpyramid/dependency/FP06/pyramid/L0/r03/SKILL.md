---
name: dependency-fp06-r03
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The calibration of drawing fragments (east/west sheets) and the assembled mosaic is required to validate the final model for publication.  

**Observations:**  
- The trajectory completed steps to generate walls, openings, and axes but omitted calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`).  
- The final `publish` action was **rejected**, indicating the system requires calibration to confirm the assembled model (`assembled_plan`) meets quality standards.  
- The `metric_mosaic` (produced by `calibrate_mosaic`) is in the inventory, but no calibration steps were executed, suggesting a missing prerequisite for acceptance.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could the `assembled_plan` be sufficient without explicit calibration?  
- **Evidence Rules Out:** The rejection of `publish` confirms calibration is a **required validation step** for the deliverable, as the system enforces alignment of fragments and metrics.  

**Alternative Explanations:**  
- The calibration might be redundant if `assembled_plan` is already validated, but the rejection implies the system treats calibration as a mandatory check.  
- The missing calibration steps could have been a strategic omission, but the outcome demonstrates that calibration is a **non-negotiable condition** for submission.  

**Applicability:**  
This rule applies to work orders requiring calibrated assemblies, ensuring fragments (`east_metric`, `west_metric`) and the mosaic (`metric_mosaic`) are aligned before final export.
