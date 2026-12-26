---
name: dependency-fp08-r18
description: |
  Provisional Skill: Floor-Plan Model Completion
---

# Floor-Plan Model Completion

## Purpose
Generate a complete floor-plan model with rooms, walls, and door openings by composing foundational structural elements

## When to Use
When delivering `complete_model` (room floors + walls with door openings) requires both floor slabs and walls-with-openings

## Inputs / Expected Context
- `wall_axes` from extracted planar geometry
- `assembled_plan` with metric calibration
- `split_axes` from intersection processing
- `wall_solids` from extruded walls
- `door_positions` from resolved door coordinates

## Workflow
1. Generate wall network and room boundaries using [reuse skill: wall-network-and-room-boundary-generation | when: wall axes processing | provides: wall network and room boundaries]
2. Build floor slabs using `build_floor_slabs` with generated `room_boundaries`
3. Extrude walls to create `wall_solids` via `extrude_walls`
4. Resolve door positions in model coordinates using `resolve_door_positions`
5. Cut openings in wall solids using `cut_openings` with `door_positions` and `wall_solids`

## Verification
Confirm presence of both `floor_slabs` and `walls_with_openings` in confirmed inventory

## Constraints / Guardrails
- Requires metric calibration through `assembled_plan`
- Cannot proceed without valid `wall_axes` input
- Outputs are prerequisites for final model delivery

## Output
- `complete_model` (room floors + walls with door openings)
