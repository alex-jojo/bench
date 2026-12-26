---
name: dependency-fp12-r02
description: |
  Skill: Cut openings after wall extrusion and door position resolution using shared capabilities
---

# Skill: Cut Openings After Wall Extrusion and Door Positioning  
## Purpose  
Produce `walls_with_openings` by applying `cut_openings` after ensuring wall solids exist and door positions are resolved.  

## When to Use  
When `wall_solids` and `door_positions` are available in the inventory. Requires wall geometry to be fully resolved (via `extrude_walls` or `weld_endpoints`).  

## Inputs / Expected Context  
- `wall_solids` (from `extrude_walls`) or `wall_network` (from `weld_endpoints`)  
- Validated wall geometry ensuring no missing intersections or endpoints  
- [reuse skill: resolve-door-positions | when: wall geometry resolved | provides: door positions]  

## Workflow  
1. Confirm `wall_solids` or `wall_network` exists from prior processing  
2. [reuse skill: resolve-door-positions | when: wall geometry resolved | provides: door positions]  
3. Apply `cut_openings` tool with resolved door positions to generate `walls_with_openings`  

## Verification  
Confirm `walls_with_openings` appears in `available_outputs` after execution.  

## Constraints / Guardrails  
- Requires explicit wall geometry input (network or solids)  
- Cannot operate on 2D footprints or unconnected axes  
- Must precede `cut_openings` in workflows requiring physical openings  

## Output  
`walls_with_openings` - Wall solids with scheduled door openings removed
