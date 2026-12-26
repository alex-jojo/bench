---
name: dependency-fp07-r09
description: |
  Provisional Skill: **Wall Extrusion and Opening Cuts are Required for Complete Model**
---

### Provisional Skill: **Wall Extrusion and Opening Cuts are Required for Complete Model**

**Supported Rules:**  
1. **Extrude Walls Before Cutting Openings:**  
   - The trajectory failed to publish because `wall_solids` (produced by `extrude_walls`) and `walls_with_openings` (produced by `cut_openings`) were missing. These outputs are prerequisites for a complete model, as they define the full-height walls and scheduled door openings.  
   - **Applicability:** This rule applies when the target deliverable requires both wall solids and openings.  

2. **Order of Operations:**  
   - `extrude_walls` must precede `cut_openings` to ensure wall solids exist before openings are cut.  
   - **Applicability:** Critical for workflows involving wall assembly and door scheduling.  

**Unresolved Cases:**  
- **Missing Calibration Steps:** The trajectory did not use `calibrate_mosaic` or `stitch_sheets`, but these were already in the starting stock (`assembled_plan`). This suggests calibration might not be required here, but it remains untested.  
- **Alternative Outputs:** The absence of `metric_mosaic` (from `calibrate_mosaic`) or `room_boundaries` (from `trace_rooms`) might not affect the outcome, as `room_boundaries` was already produced.  

**Evidence Rules Out:**  
- Resolving door positions (`resolve_door_positions`) alone is insufficient. The trajectory’s rejection confirms that `walls_with_openings` (requiring `cut_openings`) is mandatory.  

**Untested Possibility:**  
- Could `wall_network` (from `weld_endpoints`) or `split_intersections` (from `split_intersections`) be required for the complete model? The trajectory omitted these, but the starting stock included `wall_network`, so their absence may not impact the outcome.  

**Trajectory Reference:**  
- **ID:** R09 (FP07)  
- **Observation:** Publication failed due to missing `wall_solids` and `walls_with_openings`.  

This skill emphasizes the necessity of extruding walls and cutting openings in sequence, while preserving ambiguity around calibration and network splitting.
