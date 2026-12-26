---
name: dependency-fp03-r16
description: |
  Skill: **Sequential Processing for Walls with Openings**
---

### Skill: **Sequential Processing for Walls with Openings**  
**Supported Rules**:  
1. **Dependency Chain**: To produce `walls_with_openings`, the following steps must occur in order:  
   - **`resolve_door_positions`** (to determine opening locations) must precede **`cut_openings`** (to apply openings to wall solids).  
   - **`extrude_walls`** (to generate `wall_solids`) must occur before **`cut_openings`** (since openings are cut from wall solids).  
   - **`build_wall_footprints`** (to create `wall_footprints`) must precede **`extrude_walls`** (as footprints are prerequisites for extrusion).  

2. **Inventory Utilization**: Starting outputs like `assembled_plan`, `wall_network`, and `split_axes` are prerequisites but do not replace required steps (e.g., `build_wall_footprints` and `extrude_walls`).  

**Applicability**:  
This sequence applies when the target output is `walls_with_openings` and the starting inventory includes `assembled_plan`, `wall_network`, and `split_axes` (as in trajectory R16).  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` be applied directly to `wall_network` without `wall_solids`? Trajectory R16 rules this out by explicitly using `wall_solids` as input.  
- **Redundancy**: Steps like `trace_rooms` or `stitch_sheets` (present in starting_stock) are not required here, but their absence does not invalidate the skill.  

**Citations**:  
- Trajectory R16 demonstrates success via `resolve_door_positions → cut_openings` and `build_wall_footprints → extrude_walls`.  
- Failure to resolve door positions or extrude walls would void the `walls_with_openings` output (as seen in invalid action formats).  

**Note**: This skill does not generalize to all instances (e.g., if `wall_solids` are preexisting).
