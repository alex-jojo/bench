---
name: extrude-and-cut
description: |
  Extrudes walls from footprints and cuts openings using door positions to produce walls with openings.
---

### Skill: Extrude and Cut Walls

**Purpose**  
Generates `walls_with_openings` by first extruding walls from footprints and then cutting openings based on pre-resolved door positions.

**When to Use**  
After wall footprints are established and door positions are resolved. Required when `walls_with_openings` is the target output and `wall_solids` must exist as a prerequisite.

**Inputs / Expected Context**  
- `wall_footprints` (from `build_wall_footprints`)  
- `door_positions` (from `resolve_door_positions`)  

**Workflow**  
1. **Extrude Walls**: Apply `extrude_walls` to generate `wall_solids` from `wall_footprints`.  
2. **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  

**Verification**  
Confirm `wall_solids` is generated from `extrude_walls`, and `walls_with_openings` is produced via `cut_openings`. Ensure `walls_with_openings` appears in `available_outputs` before submission.

**Constraints / Guardrails**  
- **Mandatory Order**: `extrude_walls` must precede `cut_openings`.  
- **Dependency Chain**: `resolve_door_positions` is required for `cut_openings` to function.  
- **Wall Footprints Requirement**: Cannot proceed without valid `wall_footprints` from `build_wall_footprints`.  
- **No Redundancy**: Does not include unnecessary steps like `split_intersections` or `weld_endpoints`.  

**Output**  
- `wall_solids` (from `extrude_walls`)  
- `walls_with_openings` (from `cut_openings`)
