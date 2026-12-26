---
name: dependency-fp08-r10
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow

**Supported Rules:**  
- **Trace rooms** (`trace_rooms`) must precede floor slab construction to define room boundaries.  
- **Build floor slabs** (`build_floor_slabs`) requires `room_boundaries` (produced by `trace_rooms`) as input.  
- **Resolve door positions** (`resolve_door_positions`) and **cut openings** (`cut_openings`) are required to finalize wall solids with openings before submission.  
- **Publish** (`publish`) is valid only when `floor_slabs` and `walls_with_openings` are in inventory, alongside pre-existing `wall_solids` (from starting_stock).  

**Applicability:**  
This sequence applies when starting_stock includes `assembled_plan`, `wall_solids`, and `wall_network`, as in trajectory **R10**. The steps `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish` achieve the target `complete_model` with minimal calls.  

**Unresolved Cases:**  
- Untested: Whether `calibrate_east_sheet`/`calibrate_west_sheet` could be omitted if `metric_mosaic` (from starting_stock) suffices for calibration.  
- Evidence rules out: Repeating `extrude_walls` (already in starting_stock) or reusing incomplete outputs like `wall_footprints` (pre-existing but unused in this path).  

**Cited Trajectory:** R10 (successful outcome with observed steps).
