---
name: dependency-fp08-r14
description: |
  Resolve door positions before cutting wall openings with prerequisite wall network processing
---

# Resolve Door Positions Before Cutting Openings

## Purpose
Generate door positions in model coordinates and cut openings in walls, ensuring wall network and room boundary data is available as a prerequisite

## When to Use
When preparing to cut openings in walls (`cut_openings`) and door positions are not pre-existing in the inventory

## Inputs / Expected Context
- `wall_axes` from extracted planar geometry
- `assembled_plan` with metric calibration
- `split_axes` from intersection processing

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: wall axes and intersections are processed | provides: connected wall network and room boundaries]
2. Locate each scheduled opening in model coordinates (`resolve_door_positions`)
3. Cut the scheduled openings in the wall solids (`cut_openings`)

## Verification
Confirm presence of `walls_with_openings` in confirmed inventory

## Constraints / Guardrails
- Requires metric calibration through `assembled_plan`
- Cannot proceed without valid `wall_axes` input
- `resolve_door_positions` must be executed before `cut_openings`
- Outputs depend on successful completion of wall network generation

## Output
- `walls_with_openings` (wall solids with cut openings)
