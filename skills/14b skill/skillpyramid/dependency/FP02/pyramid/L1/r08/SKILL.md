---
name: dependency-fp02-r08
description: |
  Provisional Skill: Floor Slab Dependency for Model Completion
---

# Provisional Skill: Floor Slab Dependency for Model Completion

## Purpose
Ensure model completeness by generating floor slabs alongside walls with openings, addressing missing deliverable components in failed publication attempts.

## When to Use
When a `complete_model` deliverable requires both `walls_with_openings` and `floor_slabs`, but `floor_slabs` is missing from the inventory despite successful wall operations.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `split_axes` (from split_intersections)
- `wall_network` (from weld_endpoints)
- `wall_footprints` (from build_wall_footprints)
- `assembled_plan` (from stitch_sheets)
- `room_boundaries` (from trace_rooms)

## Workflow
1. [reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings]
2. Execute `build_floor_slabs` to generate `floor_slabs` from room boundaries or assembled plan data.
3. Confirm both `walls_with_openings` and `floor_slabs` are in inventory before attempting publication.

## Verification
- Confirm `walls_with_openings` is generated via reuse reference.
- Confirm `floor_slabs` is explicitly produced by `build_floor_slabs`.
- Ensure both components are present in inventory prior to submission.

## Constraints / Guardrails
- `build_floor_slabs` must be explicitly executed; it is not implicitly derived from `assembled_plan` or `room_boundaries`.
- Reuse reference assumes `wall_footprints` are already available from prior steps.
- Publication fails if `floor_slabs` is missing, even if `walls_with_openings` is present.

## Output
`floor_slabs` (room floor slabs) and `walls_with_openings` (wall solids with openings) in confirmed inventory for `complete_model` deliverable.
