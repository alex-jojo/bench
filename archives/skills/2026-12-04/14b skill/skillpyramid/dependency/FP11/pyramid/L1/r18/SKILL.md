---
name: dependency-fp11-r18
description: |
  Floor-Plan Model Assembly with Room Boundary Reuse
---

# Floor-Plan Model Assembly with Room Boundary Reuse

## Purpose
Assemble a complete floor-plan model by composing room boundaries, wall solids, and openings through sequential processing of architectural elements.

## When to Use
When assembling a complete floor-plan model from an assembled plan, requiring room boundaries, wall extrusions, and door openings, with starting_stock containing `assembled_plan`, `wall_network`, and `split_axes`.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_network` (from weld_endpoints)
- `split_axes` (from split_intersections)
- Valid wall topology in starting_stock

## Workflow
1. [reuse skill: generate-room-boundaries | when: wall_network available | provides: room_boundaries]
2. Build floor slabs using room boundaries (R18: step 1→3)
3. Construct wall footprints from wall network (R18: step 2)
4. Extrude wall footprints into full-height solids (R18: step 2→3)
5. Resolve door positions in model coordinates (R18: step 4)
6. Cut openings in wall solids using resolved door positions (R18: step 4→5)
7. Publish final model after confirming `walls_with_openings` and `floor_slabs` (R18: step 6)

## Verification
Confirm presence of `walls_with_openings` and `floor_slabs` in inventory before publishing

## Constraints / Guardrails
- Requires valid non-intersecting wall network geometry
- Fails if wall topology contains gaps or self-intersections
- Cannot proceed without confirmed `split_axes` output
- Depends on `assembled_plan` for spatial context
- Reordering `build_wall_footprints` and `extrude_walls` is untested and may fail

## Output
Complete floor-plan model with `walls_with_openings` and `floor_slabs` ready for publication
