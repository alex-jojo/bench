---
name: dependency-fp06-r15
description: |
  Floor Slab Construction Dependency with Wall Network Reuse
---

# Floor Slab Construction Dependency

## Purpose
Ensure floor slabs are generated after wall preparations and wall network construction, addressing submission failures due to missing `floor_slabs`.

## When to Use
When preparing to build floor slabs for enclosed rooms, after completing wall operations but before final submission.

## Inputs / Expected Context
- `wall_footprints` (from starting_stock)
- `wall_solids` (from extrude_walls)
- `walls_with_openings` (from cut_openings)
- `wall_network` (via reuse of wall-axis-network-construction)

## Workflow
1. Confirm wall preparations are complete:  
   - `extrude_walls` → `wall_solids`  
   - `resolve_door_positions` → `door_positions`  
   - `cut_openings` → `walls_with_openings`  
2. [reuse skill: wall-axis-network-construction | when: wall geometry requires connectivity | provides: connected wall network]  
3. Execute `build_floor_slabs` using `wall_footprints` and `room_boundaries` (if available)

## Verification
Confirm `floor_slabs` is present in inventory before calling `publish`

## Constraints / Guardrails
- Cannot repeat prior wall operations (single-use processing)  
- Requires valid `wall_footprints` and connected wall topology  
- Must precede `publish` to avoid submission rejection  

## Output
`floor_slabs` (room floor slabs ready for submission)
