---
name: dependency-fp10-r16
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Cut Openings Dependency**: The output `walls_with_openings` requires the `cut_openings` tool, which is not executed in this trajectory. This step must follow `resolve_door_positions` to locate openings in model coordinates.  
2. **Wall Solids Requirement**: The `cut_openings` tool depends on `wall_solids` (produced by `extrude_walls`), which is missing from the trajectory. The existing `wall_footprints` (built via `build_wall_footprints`) are insufficient for this step.  
3. **Publication Condition**: The `publish` tool fails if `walls_with_openings` is not present in the inventory. This trajectory’s rejection confirms the necessity of this output.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_footprints` alone suffice for `cut_openings`? The evidence rules this out, as `cut_openings` explicitly requires wall solids.  
- **Order of Operations**: Is `extrude_walls` mandatory before `resolve_door_positions`? The trajectory skips `extrude_walls`, leaving ambiguity about whether wall footprints are adequate for door positioning.  

**Trajectory ID**: R16 (Outcome: `publication_rejected`)  
**Observation**: Steps 1–7 produce `wall_network`, `door_positions`, and `room_boundaries` but omit `extrude_walls` and `cut_openings`, leaving the required output missing.
