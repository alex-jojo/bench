---
name: dependency-fp08-r10
description: |
  Skill: Floor and Wall Assembly with Door Openings
---

### Skill: Floor and Wall Assembly with Door Openings  
**Supported Rules**:  
1. **Trace rooms first** to establish room boundaries (`trace_rooms → room_boundaries`), which is a prerequisite for building floor slabs (`build_floor_slabs`).  
2. **Build floor slabs** (`build_floor_slabs`) after tracing rooms to ensure floors align with room boundaries.  
3. **Resolve door positions** (`resolve_door_positions`) using wall solids or network (`wall_solids`/`wall_network`) from starting stock, then **cut openings** (`cut_openings`) to apply door positions to walls.  
4. **Publish** only when all components (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `metric_mosaic`) are present.  

**Applicability**:  
- Valid for workflows where `wall_solids`/`wall_network` and `assembled_plan` are pre-existing (as in this instance).  
- Requires `room_boundaries` for floor slab construction and `door_positions` to guide openings.  

**Unresolved Cases**:  
- **Alternative order**: Could `resolve_door_positions` precede `trace_rooms`? Evidence rules this out here, as `room_boundaries` was needed for floor slabs, which were built before door positions.  
- **Missing calibration**: The `metric_mosaic` from starting stock bypasses needing `calibrate_east_sheet`/`calibrate_west_sheet`, but this may not apply to all instances.  

**Citation**: Trajectory `R10` (FP08) demonstrates this sequence achieving a successful publication (`task_success: true`).
