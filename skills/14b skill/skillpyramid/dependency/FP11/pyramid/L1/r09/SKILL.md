---
name: dependency-fp11-r09
description: |
  Ensure wall solids with openings are generated before submission using shared room boundary processing
---

# Ensure Wall Solids with Openings Are Generated Before Submission

## Purpose
Verify that wall solids with openings are properly generated before final model publication, leveraging shared room boundary processing

## When to Use
When preparing to publish the complete model, especially when wall_network is available from prior processing

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_axes` (from extract_wall_axes)
- `split_axes` (from split_intersections)
- `wall_solids` (from extrude_walls)

## Workflow
1. Split wall axes at intersections using `split_intersections`
2. Weld coincident endpoints into continuous walls using `weld_endpoints`
3. [reuse skill: generate-room-boundaries | when: room boundary generation | provides: room_boundaries]
4. Generate full-height wall solids using `extrude_walls`
5. Cut scheduled openings in wall solids using `cut_openings`
6. Confirm both `floor_slabs` and `walls_with_openings` are in inventory before publishing

## Verification
Check that `walls_with_openings` exists in inventory and `publish` action succeeds

## Constraints / Guardrails
- Requires valid wall geometry in `assembled_plan`
- Fails if wall network is incomplete or self-intersecting
- Cannot proceed without `split_axes` output
- Must ensure `floor_slabs` are generated separately

## Output
`walls_with_openings` containing wall geometry with openings ready for final model publication
