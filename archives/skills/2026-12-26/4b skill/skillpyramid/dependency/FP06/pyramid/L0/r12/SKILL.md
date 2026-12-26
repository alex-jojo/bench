---
name: dependency-fp06-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of steps to produce `floor_slabs` involves first welding wall endpoints (`weld_endpoints`), then building wall footprints (`build_wall_footprints`), tracing room boundaries (`trace_rooms`), and finally building floor slabs (`build_floor_slabs`). This sequence is valid when `wall_network`, `wall_footprints`, and `room_boundaries` are available in the inventory.  

**Supported Rules:**  
- `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_footprints` (from `build_wall_footprints`) to generate `floor_slabs`.  
- `weld_endpoints` is prerequisite to `build_wall_footprints` to ensure coherent wall networks.  
- The trajectory confirms that `floor_slabs` can be produced directly after `trace_rooms` and `build_wall_footprints` without additional calibration steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`).  

**Untested Possibility:**  
Could `calibrate_mosaic` (producing `metric_mosaic`) be required for `floor_slabs`? The trajectory does not include this step, but the task succeeds without it, suggesting it is not necessary for this instance.  

**Evidence Rules Out:**  
- Repeating `weld_endpoints` or `build_floor_slabs` is invalid, as the trajectory shows single-use processing.  
- `split_intersections` or `extract_wall_axes` are not needed here, as `wall_network` and `room_boundaries` suffice for `floor_slabs`.  

**Unresolved Cases:**  
- Whether alternative tools (e.g., `stitch_sheets`) could replace `weld_endpoints` in this context.  
- If `metric_mosaic` is required for validation beyond the `floor_slabs` deliverable.  

**Trajectory ID:** R12  
**Key Observations:**  
- `floor_slabs` is added to `available_outputs` after `trace_rooms` and `build_wall_footprints`.  
- `publish` is called successfully once `floor_slabs` is confirmed in the inventory.
