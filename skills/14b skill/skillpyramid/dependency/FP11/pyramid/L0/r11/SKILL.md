---
name: dependency-fp11-r11
description: |
  Provisional Skill: Floor Slab Workflow for Enclosed Rooms
---

### Provisional Skill: Floor Slab Workflow for Enclosed Rooms

**Established Rules from Observations (Trajectory R11):**
- **Required sequence**: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.
- **Critical dependency**: `trace_rooms` (produces `room_boundaries`) is mandatory to identify room boundaries before `build_floor_slabs` can generate floor slabs.
- **Invalid step**: `resolve_door_positions` is unrelated to floor slab delivery and voids the candidate when executed prematurely (observed in step 5).

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested**: Whether `calibrate_mosaic` or `calibrate_east/west_sheet` are needed for floor slabs (not required here, as starting_stock already includes `east_metric` and `west_metric`).
- **Ruled Out**: `resolve_door_positions` is unnecessary for the floor slab deliverable (failed attempt in step 5 confirms this).

**Alternative Explanations Preserved:**
- The failure in step 5 might have been due to missing prerequisites for `resolve_door_positions` (e.g., `wall_solids` from `extrude_walls`), but this tool is irrelevant to the target deliverable (`floor_slabs`). Future tasks should prioritize `trace_rooms` over door-related operations when the goal is room floors.
