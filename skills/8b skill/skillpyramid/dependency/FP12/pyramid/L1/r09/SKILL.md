---
name: dependency-fp12-r09
description: |
  Ensure wall extrusion and opening cuts are completed for model integrity
---

### Provisional Skill: Wall Extrusion and Opening Cuts Are Required for Complete Model  
**Purpose**  
Verify that wall extrusion and opening cuts are completed to achieve a fully realized model with door openings.  

**When to Use**  
When deliverables require walls with scheduled openings, ensuring both extrusion and cutting operations are completed.  

**Inputs / Expected Context**  
- `wall_network` (from `weld_endpoints`) or `wall_solids` (from `extrude_walls`)  
- Validated wall geometry ensuring no missing intersections or endpoints  
- Prior execution of `extrude_walls` to produce `wall_solids`  

**Workflow**  
1. Execute `extrude_walls` to generate `wall_solids`  
2. [reuse skill: resolve-door-positions | when: wall geometry is resolved | provides: door positions]  
3. Execute `cut_openings` using `door_positions` to produce `walls_with_openings`  
4. Publish final model with complete wall openings  

**Verification**  
Confirm `walls_with_openings` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires explicit wall geometry input (network or solids)  
- Cannot operate without prior `extrude_walls` execution  
- Must include `cut_openings` after door position resolution  
- Fails if `door_positions` or `wall_solids` are missing  

**Output**  
`walls_with_openings` - Fully extruded walls with scheduled door openings
