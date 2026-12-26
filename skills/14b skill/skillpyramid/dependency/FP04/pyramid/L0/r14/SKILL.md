---
name: dependency-fp04-r14
description: |
  Provisional Skill: Wall Model with Openings
---

### Provisional Skill: Wall Model with Openings

**Supported Rule**:  
To deliver *walls_with_openings*, the sequence **extrude_walls → trace_rooms → resolve_door_positions → cut_openings** is required. This trajectory (R14) confirms that:  
- `extrude_walls` generates `wall_solids` (prerequisite for cutting openings).  
- `trace_rooms` identifies room boundaries, which may inform opening placement.  
- `resolve_door_positions` locates openings in model coordinates, enabling `cut_openings` to execute successfully.  
- All intermediate outputs (`wall_solids`, `room_boundaries`, `door_positions`) must be present before publishing.  

**Applicability**:  
This rule applies when the starting stock includes `wall_footprints`, `split_axes`, and `assembled_plan` (as in R14). The required output `walls_with_openings` depends on processing `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  

**Unresolved Cases**:  
- No evidence confirms whether `trace_rooms` is strictly necessary or if `resolve_door_positions` could bypass it.  
- Alternative paths (e.g., reordering `resolve_door_positions` and `trace_rooms`) are untested in this instance.  

**Observations from R14**:  
- `cut_openings` succeeded only after `resolve_door_positions` provided `door_positions`.  
- The final publication required all artifacts in `available_outputs`, including `walls_with_openings`.  

**Note**: This skill is provisional and derived from a single trajectory. Other instances may require different dependencies or additional steps.
