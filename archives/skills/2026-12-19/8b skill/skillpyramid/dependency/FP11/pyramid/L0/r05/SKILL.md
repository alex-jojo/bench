---
name: dependency-fp11-r05
description: |
  Skill: Dependency Chain for Wall Openings
---

### Skill: Dependency Chain for Wall Openings  
**Supported Rule**: To produce `walls_with_openings`, the intermediate outputs `wall_solids` and `door_positions` must be available. This requires prior execution of `extrude_walls` and `resolve_door_positions`, respectively.  
**Applicability**: Valid in this instance (trajectory R05) where starting_stock lacked `wall_solids` and `door_positions`.  
**Unresolved Cases**: If `door_positions` were already present in starting_stock, `resolve_door_positions` could be omitted.  
**Observations**:  
- Trajectory R05 confirms that `cut_openings` succeeded only after `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) were available.  
- The sequence `extrude_walls → resolve_door_positions → cut_openings` is critical here, as skipping any step would leave a required input missing.  
**Tested Possibility**: The dependency chain is necessary in this case.  
**Rule Exclusion**: The evidence rules out alternative paths (e.g., using `build_wall_footprints` directly for openings).  
**Caveat**: This rule applies to this instance; other workflows might vary based on starting_stock.
