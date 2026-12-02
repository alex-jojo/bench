---
name: dependency-fp12-r15
description: |
  Build floor slabs using room boundaries and resolved door positions from wall geometry.
---

# Dependency FP12 R15: Floor Slab Construction with Door Position Resolution

## Purpose
Construct floor slabs using room boundaries and resolved door positions from wall geometry.

## When to Use
After wall network formation (`weld_endpoints`) and room boundary identification (`trace_rooms`). Required when starting stock lacks `room_boundaries` or door position data.

## Inputs / Expected Context
- `wall_axes` and `split_axes` from initial stock
- Valid wall geometry ensuring no missing intersections or endpoints

## Workflow
1. Execute `weld_endpoints` to generate `wall_network` from available wall axes  
2. Execute `trace_rooms` to derive `room_boundaries` from `wall_network`  
3. [reuse skill: resolve-door-positions | when: wall geometry resolved | provides: door positions] to determine door placements using `wall_network`  
4. Execute `build_floor_slabs` to create floor slabs using `room_boundaries` and door position data  

## Verification
Confirm `door_positions` appears in `available_outputs` after `resolve_door_positions` execution, and `floor_slabs` appears after `build_floor_slabs`.

## Constraints / Guardrails
- Requires explicit wall geometry input (network or solids) for door position calculation  
- Cannot operate on 2D footprints or unconnected axes  
- Must precede `build_floor_slabs` in workflows requiring physical floor slab construction  
- Depends on valid `room_boundaries` for accurate slab placement
