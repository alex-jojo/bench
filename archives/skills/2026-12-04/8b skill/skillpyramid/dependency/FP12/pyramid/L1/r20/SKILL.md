---
name: dependency-fp12-r20
description: |
  Wall and Door Integration Workflow with Reused Door Positioning
---

# Wall and Door Integration Workflow with Reused Door Positioning  
## Purpose  
Integrate wall construction with door positioning and opening creation using a reusable door resolution skill.  

## When to Use  
For workflows requiring wall extrusion, door coordinate calculation, and physical opening creation. Requires wall geometry (solids or network) and floor slabs for final publication.  

## Inputs / Expected Context  
- `wall_solids` (from `extrude_walls`) or `wall_network` (from `weld_endpoints`)  
- Validated wall geometry ensuring no missing intersections or endpoints  
- `floor_slabs` (from starting_stock) for final model publication  

## Workflow  
1. Execute `build_wall_footprints` to define wall bases  
2. Run `extrude_walls` to generate 3D wall solids  
3. [reuse skill: resolve-door-positions | when: wall geometry resolved | provides: door positions]  
4. Use `cut_openings` with `door_positions` and `wall_solids` to create openings  
5. Finalize with `publish` using `walls_with_openings` and `floor_slabs`  

## Verification  
Confirm `door_positions` appears in `available_outputs` after door resolution step. Validate `walls_with_openings` exists before publication.  

## Constraints / Guardrails  
- Requires explicit wall geometry input (network or solids)  
- Cannot operate on 2D footprints or unconnected axes  
- Must precede `cut_openings` in workflows requiring physical openings  
- Dependent on standalone `resolve-door-positions` skill for coordinate calculation  

## Output  
`walls_with_openings` - Walls with scheduled door openings ready for publication
