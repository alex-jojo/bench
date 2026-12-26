---
name: dependency-fp08-r17
description: |
  Provisional Skill for Wall Model Delivery (Instance FP08) with shared wall processing
---

# Provisional Skill for Wall Model Delivery (Instance FP08)

## Purpose
Deliver `walls_with_openings` by extruding walls, resolving door positions, and cutting openings while reusing shared wall network logic

## When to Use
When finalizing wall models with scheduled openings after metric calibration and room boundary definition

## Inputs / Expected Context
- `wall_axes` from extracted planar geometry
- `assembled_plan` with metric calibration
- `split_axes` from intersection processing
- [reuse skill: wall-network-and-room-boundary-generation | when: preparing wall model | provides: wall network and room boundaries]

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: preparing wall model | provides: wall network and room boundaries]
2. Generate full-height wall solids (`extrude_walls`)
3. Resolve door positions using room boundaries (`resolve_door_positions`)
4. Cut scheduled openings in wall solids (`cut_openings`)

## Verification
Confirm presence of `walls_with_openings` in confirmed inventory after all steps complete

## Constraints / Guardrails
- Requires valid `wall_network` and `room_boundaries` from shared processing
- Cannot proceed without completed `extrude_walls` output
- Door positioning depends on accurate room boundary data

## Output
- `walls_with_openings` (final wall model with openings)
