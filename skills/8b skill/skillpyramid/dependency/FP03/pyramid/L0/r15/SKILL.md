---
name: dependency-fp03-r15
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver the required `door_positions`, the tool `resolve_door_positions` must be executed after obtaining `walls_with_openings` or `wall_solids`.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks this artifact.  
**Observations**:  
- The trajectory failed to produce `door_positions`, as it was absent from `available_outputs` at publication.  
- The steps included `split_intersections`, `weld_endpoints`, and `build_wall_footprints`, but not `resolve_door_positions` or `cut_openings` (which produces `walls_with_openings`).  
- The rejection of `publish` confirms the absence of the required output.  

**Unresolved Cases**:  
- The exact prerequisites for `resolve_door_positions` (e.g., `walls_with_openings` vs. `wall_solids`) remain untested.  
- The sequence of operations (e.g., extruding walls before resolving door positions) is not validated here.  

**Caveat**: A single trajectory cannot confirm whether `resolve_door_positions` requires `walls_with_openings` or other inputs. The evidence rules out `build_wall_footprints` alone as sufficient.
