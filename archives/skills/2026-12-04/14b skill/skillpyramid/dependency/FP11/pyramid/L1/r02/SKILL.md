---
name: dependency-fp11-r02
description: |
  Build Floor Slabs After Wall Processing with Reused Room Boundary Generation
---

# Build Floor Slabs After Wall Processing

## Purpose
Generate floor slabs for the complete_model deliverable by reusing room boundary processing and ensuring all prerequisites are met.

## When to Use
After wall network processing is complete and room boundaries are available, but before final model publication.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_axes` (from extract_wall_axes)
- `split_axes` (from split_intersections)

## Workflow
[reuse skill: generate-room-boundaries | when: wall network processing | provides: room_boundaries]
- Execute `build_floor_slabs` using the generated `room_boundaries` as input

## Verification
Confirm both `room_boundaries` (via reuse) and `floor_slabs` exist in inventory before submission

## Constraints / Guardrails
- Requires valid wall geometry in `assembled_plan`
- Fails if wall network is incomplete or self-intersecting
- Cannot proceed without `split_axes` output
- Must execute `build_floor_slabs` explicitly before `publish`

## Output
`floor_slabs` containing room floor geometry for final model completion
