---
name: dependency-fp12-r19
description: |
  Generate walls with openings by resolving door positions and cutting openings.
---

# Generate Walls with Openings  
## Purpose  
Create walls with scheduled door openings by first determining door positions and then applying openings to wall solids.  

## When to Use  
When `wall_solids` (from `extrude_walls`) are available and door openings need to be scheduled. Requires wall geometry input to derive door positions.  

## Inputs / Expected Context  
- `wall_solids` (from `extrude_walls`)  
- Validated wall geometry ensuring no missing intersections or endpoints  

## Workflow  
1. [reuse skill: resolve-door-positions | when: wall_solids available | provides: door_positions]  
2. Execute `cut_openings` using `door_positions` as input to produce `walls_with_openings`  

## Verification  
Confirm `walls_with_openings` appears in `available_outputs` after execution.  

## Constraints / Guardrails  
- Requires explicit wall solids input  
- Cannot operate on 2D footprints or unconnected axes  
- Must precede `cut_openings` in workflows requiring physical openings  

## Output  
`walls_with_openings` - Wall solids with scheduled door openings applied
