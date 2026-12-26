---
name: dependency-fp11-r05
description: |
  Provisional Skill: Wall Model Construction with Openings
---

### Provisional Skill: Wall Model Construction with Openings

**Supported Rules**  
- **Required Sequence**: To deliver `walls_with_openings`, the following steps are confirmed necessary in this case:  
  1. `build_wall_footprints` (to establish foundational wall geometry).  
  2. `extrude_walls` (to generate full-height wall solids from footprints).  
  3. `resolve_door_positions` (to map openings to model coordinates).  
  4. `cut_openings` (to finalize wall solids with openings).  
  5. `publish` (when `walls_with_openings` is confirmed in inventory).  

**Applicability**  
- This sequence succeeded in **trajectory R05**, where `starting_stock` included `wall_network` and `split_axes` but not `walls_with_openings`. The steps filled gaps in the required output by leveraging intermediate outputs like `wall_solids` and `door_positions`.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `resolve_door_positions` precede `extrude_walls` if door data is derived from `wall_axes` or `room_boundaries` (already in `starting_stock`)?  
  - Might `build_wall_footprints` be redundant if `wall_network` (in `starting_stock`) suffices for extrusion?  
- **Evidence-Ruled-Out Cases**:  
  - Repeating prior operations (e.g., re-running `extrude_walls`) is invalid and voids the candidate.  
  - Publishing before `walls_with_openings` is confirmed in inventory fails (as seen in other trajectories).  

**Alternative Explanations**  
- The dependency on `build_wall_footprints` may depend on whether `wall_network` in `starting_stock` is sufficient for extrusion. This trajectory assumes it is not, but this could vary by instance.
