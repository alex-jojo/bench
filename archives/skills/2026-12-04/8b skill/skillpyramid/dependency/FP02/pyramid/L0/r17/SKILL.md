---
name: dependency-fp02-r17
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `walls_with_openings` (confirmed by trajectory R17's steps 1–3).  
   - `trace_rooms` must precede `build_floor_slabs` to ensure room boundaries (`room_boundaries`) are available for floor slab creation (steps 4–5).  

2. **Final Publication Dependency:**  
   - `publish` requires all artifacts (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, `metric_mosaic`) to be present in the inventory (step 6 in R17).  

**Observations Establish:**  
- The sequence validates that wall footprints must be extruded into solids before openings are cut (R17 step 2–3).  
- Room boundaries (`room_boundaries`) are a prerequisite for floor slabs (`floor_slabs`), ruling out alternate orders where floor slabs are built first.  

**Untested Possibility:**  
- Could `split_intersections` or `resolve_door_positions` be interleaved with other steps? (e.g., resolving door positions before extruding walls).  

**Evidence Rules Out:**  
- Attempting to publish before `floor_slabs` or `room_boundaries` are generated would fail (R17’s successful publish confirms all outputs were present).  

**Alternative Explanations:**  
- The order of `trace_rooms` and `build_floor_slabs` might vary in other instances, but this trajectory confirms their dependency in this context.  
- `calibrate_east_sheet`/`calibrate_west_sheet` are absent here, so their role in other workflows remains untested.  

**Applicability:**  
This skill applies to instances with starting_stock including `assembled_plan`, `door_positions`, `metric_mosaic`, and `wall_network`, but may not generalize to cases requiring calibration or split axes.
