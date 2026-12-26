---
name: dependency-fp06-r20
description: |
  Provisional Skill: Floor-Plan Completion Workflow with Reused Wall Preparation
---

### Provisional Skill: Floor-Plan Completion Workflow with Reused Wall Preparation  
**Supported Rules:**  
1. **Sequential Dependency:**  
   - [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` are available | provides: `walls_with_openings`, `wall_network`, `wall_solids`, `door_positions`] → `trace_rooms` → `build_floor_slabs` → `publish`  
   - Each step's output is a prerequisite for the next (e.g., `walls_with_openings` from `wall-preparation-sequence` is required for `trace_rooms`).  
   - **Applicability:** When starting_stock includes `assembled_plan`, `metric_mosaic`, and other required outputs from the reused sequence.  

2. **Publication Trigger:**  
   - `publish` is valid only when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are in `available_outputs`.  
   - **Applicability:** After completing all non-publication steps, as observed in R20.  

**Unresolved Cases:**  
- **Alternative Paths:** If `assembled_plan` or `metric_mosaic` were missing, calibrating sheets (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) might be required, but this is ruled out in R20 due to starting_stock.  
- **Missing Steps:** If `room_boundaries` were absent, `trace_rooms` would be mandatory, but R20’s success implies it was already present.  

**Caveats:**  
- This sequence assumes starting_stock includes `assembled_plan` and `metric_mosaic`, which may not hold in other instances.  
- A single successful trajectory (R20) does not confirm this is the only valid workflow; alternative orders (e.g., `weld_endpoints` before `extrude_walls`) could exist but are not tested here.  

**Citation:** Trajectory R20 (FP06) demonstrates the workflow’s validity under the given conditions.
