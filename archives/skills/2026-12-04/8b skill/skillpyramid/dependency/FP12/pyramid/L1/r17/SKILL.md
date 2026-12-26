---
name: dependency-fp12-r17
description: |
  Generate complete architectural model with required door openings
---

# Generate Complete Architectural Model with Door Openings

## Purpose
Create a fully resolved architectural model including walls, rooms, and door openings through coordinated processing steps.  

## When to Use  
For generating complete models requiring wall networks, room definitions, and door scheduling. Requires prior wall geometry resolution and validated structural elements.  

## Inputs / Expected Context  
- Valid wall network (`wall_network`) or wall solids (`wall_solids`)  
- Room boundaries (`room_boundaries`) for space definition  
- Floor slabs (`floor_slabs`) and wall footprints (`build_wall_footprints`)  
- Sufficient work units for downstream operations  

## Workflow  
1. Execute `split_intersections` → `split_axes` for axis network preparation  
2. Run `weld_endpoints` → `wall_network` to form coherent wall structure  
3. [reuse skill: resolve-door-positions | when: wall geometry resolved | provides: door positions]  
4. Use `cut_openings` → `walls_with_openings` to schedule physical door openings  
5. Verify `walls_with_openings` in available_outputs before final publication  

## Verification  
Confirm `walls_with_openings` appears in `available_outputs` after execution.  
Check for presence of `door_positions` as prerequisite for opening operations.  

## Constraints / Guardrails  
- Requires explicit wall geometry input (network or solids)  
- Cannot operate on 2D footprints or unconnected axes  
- `cut_openings` remains untested in this trajectory  
- Must precede `publish` in workflows requiring physical openings  

## Output  
`walls_with_openings` - Complete wall structure with scheduled door openings
