---
name: dependency-fp01-r19
description: |
  Provisional Skill: Completing a Floor-Plan Model
---

### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Calibration and Assembly:** Calibrate both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`), then stitch them into an assembled plan (`stitch_sheets`). This establishes a unified coordinate system for subsequent operations.  
2. **Wall Network Construction:** Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent wall network (`wall_network`). This ensures walls are connected and geometrically consistent.  
3. **Missing Components for Completion:** The `complete_model` deliverable requires additional steps not executed in the trajectory:  
   - **Build floor slabs** (`build_floor_slabs`) to create room floors.  
   - **Extrude walls** (`extrude_walls`) into full-height solids.  
   - **Cut openings** (`cut_openings`) for door positions, which depend on resolved door positions (`resolve_door_positions`).  
   - **Trace rooms** (`trace_rooms`) to define room boundaries and ensure all spatial elements are accounted for.  

**Observations:**  
- The trajectory successfully generated `assembled_plan`, `wall_network`, and related outputs but omitted critical steps for finalizing the model.  
- The `publish` step failed because the required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`) were absent.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `metric_mosaic` (from `calibrate_mosaic`) have replaced some calibration steps? The evidence rules this out, as the trajectory used `stitch_sheets` instead.  
- **Alternative Explanation:** The failure might stem from missing `resolve_door_positions` before `cut_openings`, but the trajectory did not attempt this sequence.  

**Applicability:** This skill applies to instances where the starting stock includes source sheets and metric calibrations but lacks steps for floor construction, wall extrusion, and room tracing.
