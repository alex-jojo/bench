---
name: dependency-fp06-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory R14 demonstrates a validated sequence for constructing a complete floor-plan model, leveraging existing outputs and sequential processing. Key supported rules include:  
- **Wall Network Foundation:** `weld_endpoints` is first applied to create `wall_network`, enabling subsequent wall-related operations (e.g., `build_wall_footprints`, `extrude_walls`).  
- **Door Positioning:** `resolve_door_positions` is used to map openings to model coordinates before `cut_openings`, ensuring alignment with wall solids.  
- **Room Boundaries:** `trace_rooms` is applied after wall construction to define room boundaries, which are then integrated with floor slabs (`build_floor_slabs`).  
- **Final Assembly:** `publish` is triggered only after all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in the inventory.  

**Untested Possibilities:**  
- **Calibration Omission:** The trajectory does not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`, despite their potential to refine fragment alignment. This suggests these steps may be optional in this instance but could be required in others.  
- **Alternative Splitting:** `split_intersections` (to split axes) was not used, as `split_axes` from the starting stock sufficed. This rules out the necessity of splitting axes in this case but does not preclude its use in scenarios requiring explicit axis splitting.  

**Alternative Explanations:**  
- The absence of calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) may reflect pre-existing alignment in the `assembled_plan` or `metric_mosaic`, which were already in the starting stock.  
- The success of `publish` without `split_intersections` indicates that `split_axes` from the inventory may have been sufficient for the task, though this is not universally applicable.  

**Applicability:**  
The validated steps (welding, wall construction, door resolution, room tracing, floor slabs) are applicable when the starting inventory includes `split_axes`, `wall_axes`, and `assembled_plan`. However, calibration and axis-splitting tools may be context-dependent.
