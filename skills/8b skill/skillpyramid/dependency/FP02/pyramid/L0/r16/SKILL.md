---
name: dependency-fp02-r16
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules:**  
1. **Sequential Dependencies:**  
   - `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` are required to construct walls with openings and room boundaries.  
   - These steps form a critical path for generating `walls_with_openings` and `room_boundaries`, which are prerequisites for the final deliverable.  

2. **Publication Requirements:**  
   - The `publish` tool requires all outputs from the above steps (e.g., `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) to be present in the inventory.  
   - However, the terminal outcome (`publication_rejected`) suggests missing components (e.g., `floor_slabs`) or untested dependencies (e.g., calibration steps like `calibrate_east_sheet`/`calibrate_west_sheet`).  

**Unresolved Cases:**  
- **Floor Slabs Missing:** The trajectory does not include `build_floor_slabs`, which is in the starting stock. This could be an untested possibility (floor slabs may or may not be required for the final deliverable).  
- **Calibration Gap:** The `metric_mosaic` is present but derived from `assembled_plan` and `source_sheets`, not from calibrating individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`). This could be an alternative explanation for the rejection.  

**Applicability:**  
This workflow is valid for cases where the target deliverable requires wall networks, door openings, and room boundaries. However, it does not establish whether floor slabs or calibration steps are always required.  

**Citation:** Trajectory `R16` (FP02) demonstrates the sequence but does not confirm or deny the necessity of `floor_slabs` or calibration tools.
