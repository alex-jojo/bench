---
name: dependency-fp04-r10
description: |
  Provisional Skill: Floor-Plan Assembly Sequence
---

### Provisional Skill: Floor-Plan Assembly Sequence

**Supported Rules**  
The trajectory establishes that to deliver a complete floor-plan model with rooms, walls, and door openings:  
1. **Wall network construction** (`weld_endpoints`) must precede wall footprint creation (`build_wall_footprints`).  
2. **Wall extrusion** (`extrude_walls`) requires prior wall footprints and produces `wall_solids`, which are necessary for subsequent operations like `trace_rooms` and `cut_openings`.  
3. **Room boundary identification** (`trace_rooms`) and **floor slab generation** (`build_floor_slabs`) can occur in parallel after wall solids are defined.  
4. **Door positioning** (`resolve_door_positions`) and **opening cuts** (`cut_openings`) depend on `wall_solids` and must precede final publication.  

**Applicability**  
These steps align with the starting inventory (`assembled_plan`, `split_axes`, `wall_axes`) and the required output (`complete_model`). The sequence avoids voiding candidates by reusing existing outputs (e.g., `assembled_plan`, `metric_mosaic`) and respects single-use processing constraints.  

**Unresolved Cases**  
- **Alternative orderings**: The evidence does not rule out reordering `trace_rooms` and `build_floor_slabs` if dependencies are satisfied.  
- **Untested possibilities**: Whether `split_intersections` or `calibrate_*` tools could be integrated earlier for metric alignment.  

**Observations**  
- Trajectory R10 succeeded by completing all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) before publishing.  
- Repeating prior steps (e.g., `weld_endpoints`) would void the candidate, as confirmed by the irreversible failure check in observations.  

**Caveat**  
This sequence is provisional and specific to the provided starting_stock. A single trajectory cannot confirm universal rules (e.g., `weld_endpoints` may not be required if `wall_footprints` are pre-supplied).
