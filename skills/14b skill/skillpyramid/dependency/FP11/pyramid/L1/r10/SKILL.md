---
name: dependency-fp11-r10
description: |
  Provisional Skill: Floor-Plan Model Assembly Workflow
---

# Floor-Plan Model Assembly Workflow

## Purpose
Assemble floor-plan model components using wall geometry and pre-registered plan data.

## When to Use
When assembling a floor-plan model with pre-registered wall networks and assembled plans, especially when `floor_slabs` are required for publication.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_network` (from weld_endpoints)
- `split_axes` (from split_intersections)

## Workflow
1. Use [reuse skill: generate-room-boundaries | when: wall network processing | provides: room polygon definitions] to derive `room_boundaries` from `assembled_plan`, `wall_axes`, and `split_axes`  
2. Execute `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` to generate `walls_with_openings`  
3. Confirm `walls_with_openings` and `floor_slabs` (from starting_stock) are present for `publish`

## Verification
Confirm `walls_with_openings` exists in inventory and `publish` completes successfully

## Constraints / Guardrails
- Requires valid wall geometry in `assembled_plan`
- Fails if wall network is incomplete or self-intersecting
- Cannot proceed without `split_axes` output
- Must avoid repeating prior processing steps

## Output
`walls_with_openings` and confirmed `task_success` status for publication
