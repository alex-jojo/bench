---
name: dependency-fp11-r01
description: |
  Provisional Skill: Room Floor Slab Workflow
---

# Provisional Skill: Room Floor Slab Workflow

## Purpose
Provisional workflow for generating room floor slabs through calibration, wall network processing, and boundary tracing.

## When to Use
When executing the room floor slab generation workflow in a calibrated plan with wall network data.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_axes` (from extract_wall_axes)
- `split_axes` (from split_intersections)

## Workflow
1. [reuse skill: generate-room-boundaries | when: deriving room boundaries from wall network processing | provides: room_boundaries via wall network processing]
2. Generate floor slabs using `build_floor_slabs` with dependencies on `room_boundaries` and `wall_network`

## Verification
Confirm `floor_slabs` exists in inventory after execution

## Constraints / Guardrails
- Requires valid wall geometry in `assembled_plan`
- Fails if wall network is incomplete or self-intersecting
- Cannot proceed without `split_axes` output
- `build_floor_slabs` requires both `room_boundaries` and `wall_network` to be present

## Output
`floor_slabs` containing room floor geometry
