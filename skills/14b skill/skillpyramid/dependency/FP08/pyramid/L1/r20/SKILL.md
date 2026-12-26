---
name: dependency-fp08-r20
description: |
  Provisional Skill: Floor-Plan Model Completion with Reused Wall Network
---

# Floor-Plan Model Completion with Reused Wall Network

## Purpose
Generate a complete floor-plan model with walls and door openings by reusing a shared wall network and room boundary generation process

## When to Use
When completing a floor-plan model that requires wall networks, room boundaries, and door openings

## Inputs / Expected Context
- `wall_footprints` from initial plan data
- `split_axes` from intersection processing
- [reuse skill: wall-network-and-room-boundary-generation | when: wall axes and split axes are available | provides: connected wall network and room boundaries]

## Workflow
1. Reuse wall-network-and-room-boundary-generation to generate `wall_network` and `room_boundaries`
2. Generate full-height wall solids from footprints (`extrude_walls`)
3. Locate door positions in model coordinates (`resolve_door_positions`)
4. Cut openings in wall solids (`cut_openings`)
5. Build room floor slabs (`build_floor_slabs`)
6. Export final model (`publish`)

## Verification
Confirm presence of both `walls_with_openings` and `floor_slabs` in confirmed inventory

## Constraints / Guardrails
- Requires metric calibration through `assembled_plan`
- Cannot proceed without valid `wall_axes` input
- Outputs are prerequisites for door positioning and floor slab generation

## Output
- `complete_model` (room floors and walls with door openings)
