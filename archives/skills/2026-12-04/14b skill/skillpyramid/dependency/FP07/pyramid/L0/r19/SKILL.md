---
name: dependency-fp07-r19
description: |
  Provisional Skill: Floor and Wall Assembly Dependency
---

### Provisional Skill: Floor and Wall Assembly Dependency

**Supported Rules:**  
- To deliver the `complete_model` (room floors + walls with door openings), **both** `floor_slabs` and `walls_with_openings` must be present in the confirmed inventory.  
- `walls_with_openings` requires:  
  1. `wall_solids` (from `extrude_walls`)  
  2. `door_positions` (from `resolve_door_positions`)  
  3. `cut_openings` applied to `wall_solids`.  
- `floor_slabs` requires `room_boundaries` (from `trace_rooms`).  

**Applicability:**  
- Trajectory **R19** failed at `publish` because neither `floor_slabs` nor `walls_with_openings` were present. The available outputs included `wall_footprints` (not `wall_solids`) and no door positioning data.  
- The starting stock included `west_metric` but not `room_boundaries` or `door_positions`, which are prerequisites for floors and wall openings.  

**Unresolved Cases:**  
- Whether `trace_rooms` or `resolve_door_positions` could have been inferred from earlier steps (e.g., `assembled_plan` or `wall_network`).  
- Whether `extrude_walls` (to generate `wall_solids`) could have been executed without `wall_footprints` (though `build_wall_footprints` was completed in R19).  

**Evidence-Ruled-Out Possibilities:**  
- Publishing without `floor_slabs` and `walls_with_openings` is invalid (confirmed by R19’s `publication_rejected`).  
- Reusing `wall_footprints` as a substitute for `wall_solids` in `cut_openings` is not supported by the tool definitions.  

**Untested Alternatives:**  
- Could `trace_rooms` have been run earlier to generate `room_boundaries` for `floor_slabs`?  
- Could `resolve_door_positions` have been executed before `cut_openings` to ensure door data was available?  

**Actionable Insight:**  
Prioritize generating `room_boundaries` (via `trace_rooms`) and `door_positions` (via `resolve_door_positions`) before attempting `floor_slabs` or `walls_with_openings`.
