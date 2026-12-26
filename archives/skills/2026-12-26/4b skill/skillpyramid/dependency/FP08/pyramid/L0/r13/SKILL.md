---
name: dependency-fp08-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the sequence of processing steps—`weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, and `cut_openings`—is sufficient to complete the deliverable `complete_model` when starting with `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`. The final `publish` action confirms all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) are available, satisfying the target.  

**Tested Possibility:**  
The calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) were not used in this instance, as the starting stock already includes `assembled_plan` and `metric_mosaic`, which are required for the deliverable. This suggests that calibration is not necessary here, though the evidence does not rule out scenarios where calibration might be required in other contexts.  

**Untested Possibility:**  
The use of `calibrate_mosaic` could be necessary if the `assembled_plan` or `metric_mosaic` were incomplete, but this is not confirmed in the trajectory. Alternative explanations include that the starting stock already provides sufficient calibrated outputs, or that the mosaic is pre-calibrated in this instance.  

**Applicability:**  
This skill applies to instances where the starting stock includes pre-calibrated outputs (`assembled_plan`, `metric_mosaic`) and where the required artifacts are generated through the sequence of wall/room processing steps. The sequence is validated here but not universally mandated.
