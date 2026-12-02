---
name: dependency-fp08-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
**Sequence of Operations for Complete Floor-Plan Model**  
The trajectory establishes that the required deliverable ("complete_model") is achieved by first tracing room boundaries (`trace_rooms`), then building floor slabs (`build_floor_slabs`), resolving door positions (`resolve_door_positions`), cutting openings into walls (`cut_openings`), and finally publishing the assembled model. This sequence ensures all artifacts (room_boundaries, floor_slabs, door_positions, walls_with_openings) are generated and validated before submission.  

**Supported Rules:**  
1. **Room Boundaries Precedence:** `trace_rooms` must be executed first to generate `room_boundaries`, which are required for subsequent floor slab construction.  
2. **Door Position Resolution:** `resolve_door_positions` is necessary to locate openings in model coordinates before `cut_openings` can modify wall solids.  
3. **Publish Finality:** `publish` is only valid when all required outputs (e.g., `walls_with_openings`, `floor_slabs`) are confirmed in `available_outputs`.  

**Untested Possibility:**  
The trajectory does not include calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), despite their presence in the starting stock. This suggests that calibration may not be required in this instance, though the evidence does not rule out its potential utility in other scenarios.  

**Evidence-Ruled-Out Cases:**  
- **Split Axes Redundancy:** `split_intersections` was not executed, as `split_axes` was already in the starting stock.  
- **Wall Network Omission:** `weld_endpoints` was skipped, as `wall_network` was pre-existing.  

**Alternative Explanations:**  
The success of the trajectory could alternatively be attributed to the pre-existing availability of `assembled_plan` and `metric_mosaic`, which may have bypassed the need for intermediate steps like `stitch_sheets` or `calibrate_mosaic`. However, the observed sequence explicitly relies on the specified tools to achieve the deliverable.
