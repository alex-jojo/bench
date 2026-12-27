---
name: dependency-fp09-r02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the required output `floor_slabs` is produced by the `build_floor_slabs` tool, which depends on prior steps including `stitch_sheets` (to create `assembled_plan`), `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `trace_rooms` (to generate `room_boundaries`). The availability of `east_metric` and `west_metric` from starting_stock allows skipping `calibrate_west_sheet`, as the west fragment is already calibrated.  

**Supported Rules:**  
- `build_floor_slabs` requires `room_boundaries` and `assembled_plan` (from prior steps).  
- `stitch_sheets` is necessary to combine fragments into `assembled_plan` before extracting wall axes.  
- `calibrate_east_sheet` is explicitly used, but `calibrate_west_sheet` is omitted due to `west_metric` being in starting_stock.  

**Un-tested Possibility:**  
Could `calibrate_west_sheet` be required if `west_metric` were not in starting_stock? The evidence rules out this necessity in this instance but leaves open the possibility in other contexts.  

**Alternative Explanations:**  
- The absence of `calibrate_west_sheet` in the trajectory does not definitively prove it is unnecessary; it may depend on the specific starting_stock configuration.  
- The success of `build_floor_slabs` relies on the completeness of `room_boundaries` and `assembled_plan`, which are derived from sequential steps.  

**Trajectory ID:** R02  
**Observations:**  
- `floor_slabs` is confirmed in `available_outputs` after `build_floor_slabs`.  
- `publish` is triggered only after all artifacts (including `floor_slabs`) are in the inventory.
