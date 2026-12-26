---
name: dependency-fp09-r16
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules (Confirmed by Trajectory R16):**  
- **`weld_endpoints` → `wall_network`** must precede wall-related operations (e.g., `build_wall_footprints`, `extrude_walls`) to establish connected wall structures.  
- **`resolve_door_positions` → `door_positions`** is required before `cut_openings` to ensure openings align with model coordinates.  
- **`trace_rooms` → `room_boundaries`** is necessary for defining spatial enclosures before building floors (`build_floor_slabs`).  
- **`build_floor_slabs` and `cut_openings`** are final steps for deliverables, requiring prior completion of wall solids (`wall_solids`).  
- **Publication** requires all artifacts: `floor_slabs`, `walls_with_openings`, and `room_boundaries` (implied by trajectory steps).  

**Applicability:**  
This sequence applies when starting with `assembled_plan`, `split_axes`, and `wall_axes` (as in R16's starting_stock). The order ensures dependencies (e.g., wall network before extrusion) are met.  

**Unresolved Cases:**  
- Untested: Whether `calibrate_mosaic` or `calibrate_east/west_sheet` could be omitted if `assembled_plan` is already metric-aligned.  
- Evidence rules out: Reusing `wall_axes` directly for `extrude_walls` without `weld_endpoints` (trajectory R16 voided no steps, implying dependency on `wall_network`).  

**Alternative Explanations:**  
Other trajectories might reorder `trace_rooms` and `resolve_door_positions` if door data is precomputed. However, R16 confirms the above workflow as valid.
