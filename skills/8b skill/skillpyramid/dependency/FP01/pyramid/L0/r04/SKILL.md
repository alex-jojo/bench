---
name: dependency-fp01-r04
description: |
  Skill: Wall Openings Require Extrusion and Door Positioning
---

### Skill: Wall Openings Require Extrusion and Door Positioning  
**Supported Rules:**  
1. **Extrusion is mandatory**: To produce `walls_with_openings`, the wall solids (`wall_solids`) must first be generated via `extrude_walls` from `wall_footprints`. The absence of `wall_solids` in the trajectory’s inventory (starting_stock includes `wall_footprints` but not `wall_solids`) rules out skipping extrusion.  
2. **Door positions are prerequisites**: `resolve_door_positions` (producing `door_positions`) is a required precursor to `cut_openings`, as openings depend on modeled door locations. The trajectory correctly included this step, but it was insufficient without extrusion.  
3. **Publication dependency**: `publish` requires all deliverable artifacts (`walls_with_openings`) to be present. The trajectory failed because `walls_with_openings` was never generated.  

**Unresolved Cases:**  
- **Alternative path**: Could `cut_openings` operate on `wall_network` instead of `wall_solids`? The evidence does not confirm or deny this, as the trajectory did not test it.  
- **Tool order ambiguity**: Could `trace_rooms` or `split_intersections` influence the outcome? The trajectory’s steps do not isolate these dependencies.  

**Observations from Trajectory R04:**  
- The trajectory included `resolve_door_positions` and `build_floor_slabs` but omitted `extrude_walls` and `cut_openings`.  
- The `publish` step failed because `walls_with_openings` was absent, confirming that extrusion and cutting are critical.  

**Applicability:** This skill applies to instances where `wall_footprints` are present but `wall_solids` are not, and the target output is `walls_with_openings`.
