---
name: dependency-fp12-r06
description: |
  Skill: Wall Footprints as Prerequisite for Extrusion with Door Positioning
---

### Skill: Wall Footprints as Prerequisite for Extrusion with Door Positioning  
**Purpose**  
Ensure wall footprints are generated before extrusion, and integrate door position resolution into the workflow.  

**When to Use**  
When wall geometry requires explicit footprints for extrusion and subsequent door positioning.  

**Inputs / Expected Context**  
- Valid wall geometry (2D footprints or network)  
- No missing prerequisites for `build_wall_footprints`  
- Availability of `wall_solids` or `wall_network` for door position resolution  

**Workflow**  
1. Execute `build_wall_footprints` tool with available wall geometry input  
2. Generate `wall_footprints` as output for subsequent extrusion steps  
3. Execute `extrude_walls` to generate `wall_solids`  
4. [reuse skill: resolve-door-positions | when: wall_solids available | provides: door positions]  
5. Verify `door_positions` appears in `available_outputs` for opening operations  

**Verification**  
Confirm `wall_footprints` and `wall_solids` exist in `available_outputs` after step 2 and 3, respectively. Validate `door_positions` is generated post-step 4.  

**Constraints / Guardrails**  
- Requires explicit wall geometry input (footprints or network) for both extrusion and door resolution  
- Cannot operate on 2D footprints alone without network connectivity  
- Must precede `cut_openings` in workflows requiring physical openings  

**Output**  
`wall_solids` - Full-height wall solids with resolved door positions (`door_positions`) for subsequent operations
