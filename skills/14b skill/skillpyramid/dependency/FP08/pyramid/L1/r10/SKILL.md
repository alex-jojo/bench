---
name: dependency-fp08-r10
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

# Floor-Plan Completion Workflow

## Purpose
Complete floor-plan model by generating slabs and cutting openings, relying on pre-established wall structures

## When to Use
When finalizing floor-plan output after wall network and room boundary definitions are complete

## Inputs / Expected Context
- `wall_solids` (from starting_stock or prior processing)
- `door_positions` (generated via `resolve_door_positions`)
- `wall_network` and `room_boundaries` (from [reuse skill: wall-network-and-room-boundary-generation | when: wall axes available | provides: connected walls and spatial definitions])

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: wall axes available | provides: connected walls and spatial definitions]
2. Execute `build_floor_slabs` to generate structural slabs
3. Use `resolve_door_positions` to locate openings in model coordinates
4. Execute `cut_openings` to create door openings in wall solids

## Verification
Confirm presence of both `floor_slabs` and `walls_with_openings` in confirmed inventory

## Constraints / Guardrails
- Requires pre-existing `wall_solids` or valid wall network input
- Cannot proceed without resolved door positions
- Outputs are prerequisites for final model publication

## Output
- `floor_slabs` (room structural base layers)
- `walls_with_openings` (finalized wall elements with cut openings)
