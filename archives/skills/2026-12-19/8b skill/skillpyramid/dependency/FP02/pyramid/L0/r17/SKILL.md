---
name: dependency-fp02-r17
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Wall Foundation First:** `build_wall_footprints` must precede `extrude_walls` to generate `wall_solids`, which are required for `cut_openings`.  
2. **Openings Before Rooms:** `cut_openings` (using `door_positions`) must occur before `trace_rooms` to ensure room boundaries account for openings.  
3. **Floors Last:** `build_floor_slabs` depends on `room_boundaries` from `trace_rooms` and requires prior wall completion.  
4. **Final Publication:** `publish` is valid only after all components (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are in inventory.  

**Observations from Trajectory R17:**  
- The sequence `build_wall_footprints → extrude_walls → cut_openings → trace_rooms → build_floor_slabs → publish` successfully completes the model, confirming dependencies.  
- `wall_solids` (from `extrude_walls`) and `walls_with_openings` (from `cut_openings`) are critical intermediates.  
- `room_boundaries` (from `trace_rooms`) is necessary for `build_floor_slabs`, ruling out alternative orders where floors are built before rooms.  

**Untested Possibilities:**  
- Could `trace_rooms` be performed before `cut_openings` if openings were already accounted for in `wall_footprints`? The evidence does not address this.  
- Might `build_floor_slabs` be parallelized with other steps? The trajectory’s linear execution does not confirm or deny this.  

**Reservations:**  
This sequence is validated in R17 but may not generalize to all cases (e.g., models with pre-existing walls or different opening configurations). Alternative workflows could exist if starting_stock includes `wall_solids` or `room_boundaries` by default.
