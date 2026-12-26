---
name: dependency-fp04-r19
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Rule**: To produce `walls_with_openings`, first execute `build_wall_footprints`, then `extrude_walls`, followed by `resolve_door_positions`, and finally `cut_openings`. This sequence ensures wall solids are generated, door positions are resolved, and openings are accurately cut.  

**Applicability**: Validated in trajectory **R19** (FP04), where this sequence successfully fulfilled the work order for "Deliver the walls with all scheduled openings cut." The steps were executed in order, and the final `publish` action was accepted.  

**Untested Possibilities**:  
- Alternative paths might exist (e.g., using `wall_network` directly instead of `build_wall_footprints`).  
- The role of `assembled_plan` or `metric_mosaic` in this workflow remains unexplored.  

**Ruled Out Cases**:  
- Repeating `cut_openings` after `walls_with_openings` is already produced would void the candidate (per the "single-use" constraint).  
- Skipping `resolve_door_positions` would leave openings unlocated, making `cut_openings` infeasible.  

**Preserved Alternatives**:  
- The dependency on `build_wall_footprints` may not always be required (e.g., if `wall_solids` is already available).  
- `resolve_door_positions` could theoretically be reordered relative to `extrude_walls` in some contexts.  

**Caveat**: This sequence works for the given instance but does not generalize to all scenarios.
