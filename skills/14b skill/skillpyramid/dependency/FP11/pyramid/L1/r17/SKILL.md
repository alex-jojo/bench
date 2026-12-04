---
name: dependency-fp11-r17
description: |
  Provisional Skill: Wall Opening Preparation Workflow with Reused Room Boundary Generation
---

# Wall Opening Preparation Workflow

## Purpose
Provisionally prepare wall openings for publication, ensuring prerequisites for `walls_with_openings` are met.

## When to Use
When preparing wall openings in a workflow that requires `walls_with_openings` but lacks necessary prerequisites like `wall_solids` or `door_positions`.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_axes` (from extract_wall_axes)
- `split_axes` (from split_intersections)

## Workflow
1. [reuse skill: generate-room-boundaries | when: wall_network available | provides: room_boundaries]
2. Generate wall solids using `extrude_walls` from `wall_axes`
3. Locate door positions using `resolve_door_positions` on `assembled_plan`
4. Cut openings in wall solids using `cut_openings` with `wall_solids` and `door_positions`

## Verification
Confirm `walls_with_openings` exists in inventory after execution

## Constraints / Guardrails
- Requires valid wall geometry in `assembled_plan`
- Fails if wall network is incomplete or self-intersecting
- Cannot proceed without `wall_solids` and `door_positions`

## Output
`walls_with_openings` containing wall geometry with scheduled openings
