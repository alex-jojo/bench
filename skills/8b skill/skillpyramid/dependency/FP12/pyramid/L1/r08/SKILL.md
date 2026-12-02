---
name: dependency-fp12-r08
description: |
  Skill: Floor Slab Construction Dependency with Door Position Resolution
---

# Skill: Floor Slab Construction Dependency with Door Position Resolution  
## Purpose  
Ensure floor slabs are constructed for enclosed rooms by first resolving door positions using wall geometry.  

## When to Use  
After wall geometry resolution (e.g., `weld_endpoints`) and before floor slab creation. Requires `room_boundaries` from `trace_rooms` and valid wall geometry for door positioning.  

## Inputs / Expected Context  
- `room_boundaries` (from `trace_rooms`)  
- `wall_network` or `wall_solids` (from `weld_endpoints` or `extrude_walls`)  
- Validated wall geometry ensuring no missing intersections or endpoints  

## Workflow  
1. Execute `trace_rooms` to produce `room_boundaries`  
2. [reuse skill: resolve-door-positions | when: wall geometry resolved | provides: door positions]  
3. Execute `build_floor_slabs` using `room_boundaries` and validated wall geometry  

## Verification  
Confirm `door_positions` appears in `available_outputs` after `resolve_door_positions`, and `floor_slabs` is generated post `build_floor_slabs`.  

## Constraints / Guardrails  
- Requires explicit wall geometry input (network or solids) for door positioning  
- Cannot operate on 2D footprints or unconnected axes  
- Must precede `build_floor_slabs` in workflows requiring physical floor slabs  

## Output  
`floor_slabs` - Constructed floor slabs for enclosed rooms with resolved door positions
