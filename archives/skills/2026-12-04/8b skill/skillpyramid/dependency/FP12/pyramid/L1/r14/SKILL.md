---
name: dependency-fp12-r14
description: |
  Skill: Resolving Door Positions Requires Wall Solids
---

### Skill: Resolving Door Positions Requires Wall Solids  
**Purpose**  
Ensure `resolve-door-positions` is executed after wall geometry resolution to generate door coordinates.  

**When to Use**  
When `door_positions` is required as input for subsequent operations like `cut_openings`, and wall solids or network are available.  

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints`) or `wall_solids` (from `extrude_walls`)  
- Validated wall geometry ensuring no missing intersections or endpoints  

**Workflow**  
1. Execute `extrude_walls` to produce `wall_solids`  
2. Execute `weld_endpoints` to produce `wall_network`  
3. [reuse skill: resolve-door-positions | when: wall_network available | provides: door_positions]  
4. Proceed to `cut_openings` using generated `door_positions`  

**Verification**  
Confirm `door_positions` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires explicit wall geometry input (network or solids)  
- Cannot operate on 2D footprints or unconnected axes  
- Must precede `cut_openings` in workflows requiring physical openings  
- Failure to invoke `resolve_door_positions` will prevent successful submission  

**Output**  
`door_positions` - Coordinates for scheduled door openings in model space
