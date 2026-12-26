---
name: dependency-fp05-r16
description: |
  Provisional Skill: Floor-Plan Assembly Workflow (with wall network reuse)
---

# Floor-Plan Assembly Workflow

## Purpose
Assemble a complete floor plan by constructing walls, defining room boundaries, and preparing for publication.

## When to Use
When finalizing a floor plan with wall geometry, room definitions, and slab placement, requiring `floor_slabs` and `walls_with_openings` for submission.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `assembled_plan` (from stitch_sheets, if needed for context)

## Workflow
1. Construct wall network by [reuse skill: wall-network-construction | when: wall axes available | provides: connected wall framework] to produce `wall_network` and `split_axes`.
2. Construct wall footprints using `build_wall_footprints` → produces `wall_footprints`.
3. Extrude walls into solids using `extrude_walls` → produces `wall_solids`.
4. Resolve door positions using `resolve_door_positions` → produces `door_positions`.
5. Cut openings in walls using `cut_openings` → produces `walls_with_openings`.
6. Trace rooms to define boundaries using `trace_rooms` → produces `room_boundaries`.
7. Build floor slabs using `build_floor_slabs` → produces `floor_slabs`.
8. Confirm presence of `floor_slabs` and `walls_with_openings` in inventory.
9. Submit via `publish` when all required artifacts are confirmed.

## Verification
- Confirm `walls_with_openings` and `floor_slabs` are present in available_outputs.
- Validate `wall_network` is topologically connected and consumed by downstream operations.

## Constraints / Guardrails
- Must follow `split_intersections` → `weld_endpoints` order in reused `wall-network-construction`; reversing may produce invalid geometry.
- Cannot reuse incomplete or unvalidated `wall_axes` inputs.
- Output is irreversibly consumed by downstream operations like `extrude_walls` or `resolve_door_positions`.

## Output
`floor_slabs` and `walls_with_openings` - Required artifacts for submission and model completeness.
