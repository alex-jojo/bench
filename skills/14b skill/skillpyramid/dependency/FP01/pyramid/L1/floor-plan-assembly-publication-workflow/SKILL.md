---
name: floor-plan-assembly-publication-workflow
description: |
  Assemble and publish a complete floor-plan model by integrating wall networks, door positions, and room boundaries.
---

# Floor-Plan Assembly and Publication Workflow

## Purpose
Provide a structured workflow for assembling a complete floor-plan model from calibrated fragments and publishing it with all required deliverables.

## When to Use
When the target deliverable is a complete floor-plan model (`complete_model`) requiring both structural walls with openings and room-specific floor slabs.

## Inputs / Expected Context
- Starting stock: `east_metric`, `west_metric`, `source_sheets`, `assembled_plan`, `wall_network`, `split_axes`, `room_boundaries`, `wall_solids`, `door_positions`, `walls_with_openings`, `floor_slabs`

## Workflow
1. **Plan Assembly**: Calibrate and stitch drawing fragments (`stitch_sheets`) to form a unified `assembled_plan`.
2. **Wall Network Construction**: Extract wall axes, split intersections, and weld endpoints to generate a coherent `wall_network`.
3. **Door Positioning**: Resolve door positions in model coordinates using `resolve_door_positions` and `assembled_plan`.
4. **Wall Processing**: Extrude walls to create `wall_solids`, then cut openings to produce `walls_with_openings`.
5. **Room Boundaries**: Trace enclosed rooms from the wall network to derive `room_boundaries`.
6. **Floor Slab Generation**: Build floor slabs for each room using `build_floor_slabs`.
7. **Final Publication**: Confirm all required outputs (`walls_with_openings`, `floor_slabs`) are in inventory before publishing the `complete_model`.

## Verification
- Confirm `walls_with_openings` and `floor_slabs` are present in inventory.
- Ensure no unexecuted dependencies or voided processing steps.
- Validate that `publish` is called only after all deliverables are confirmed.

## Constraints / Guardrails
- All lower-level steps must be completed in the specified order.
- Reusing incomplete or missing intermediate outputs voids the candidate.
- Publication requires both `walls_with_openings` and `floor_slabs` to be explicitly generated.

## Output
A complete floor-plan model (`complete_model`) with structural walls, scheduled openings, and room-specific floor slabs.
