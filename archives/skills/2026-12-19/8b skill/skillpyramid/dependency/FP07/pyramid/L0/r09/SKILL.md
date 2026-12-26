---
name: dependency-fp07-r09
description: |
  Skill: Constructing Walls with Openings Requires Extrusion and Cutting
---

### Skill: Constructing Walls with Openings Requires Extrusion and Cutting  
**Supported Rules**:  
1. **Extrusion Prerequisite**: To generate walls_with_openings, walls must first be extruded into full-height solids (via `extrude_walls`), as wall_network alone cannot directly produce wall_solids.  
2. **Cutting Dependency**: `cut_openings` requires both wall_solids and door_positions as inputs. Resolving door positions (`resolve_door_positions`) alone is insufficient without prior wall extrusion.  
3. **Publication Condition**: The `publish` tool fails if `walls_with_openings` is missing from the inventory, as it is a required component of `complete_model`.  

**Applicability**:  
- **Valid in this instance**: The trajectory omitted `extrude_walls` and `cut_openings`, leaving `walls_with_openings` uncreated. This explains the publication rejection (trajectory R09).  
- **Untested possibility**: Could `walls_with_openings` be derived from `wall_network` and `door_positions` without extrusion? The evidence rules this out, as `wall_network` is a 2D axis network, not 3D solids.  

**Unresolved Cases**:  
- If `wall_solids` were present, would `cut_openings` suffice? The trajectory’s missing `extrude_walls` step prevents confirmation.  
- Could `assembled_plan` or `split_axes` bypass the need for `wall_network`? The starting_stock includes `wall_network`, suggesting it is a required intermediate.  

**Citation**: Trajectory R09’s failure confirms that `walls_with_openings` is mandatory for publication, but its construction depends on steps not executed in this instance.
