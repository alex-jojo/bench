---
name: wall-openings-preparation
description: |
  Canonical skill for preparing walls with scheduled openings via standardized sequence
---

# Wall Openings Preparation

## Purpose
Standardize the creation of walls with openings through a validated sequence of operations.

## When to Use
When the target deliverable requires `walls_with_openings` and the starting inventory includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_network`, and `floor_slabs`.

## Inputs / Expected Context
- `assembled_plan` for coordinate alignment
- `metric_mosaic` for calibration reference
- `room_boundaries` for spatial context
- `split_axes` and `wall_axes` for geometry foundation
- `wall_network` for coherent wall structure
- `floor_slabs` as base layer
- `wall_footprints` (derived from `build_wall_footprints`)

## Workflow
1. [reuse skill: build_wall_footprints | when: wall footprints needed | provides: wall footprints]
2. [reuse skill: extrude_walls | when: walls need height | provides: wall_solids]
3. [reuse skill: resolve_door_positions | when: openings required | provides: door_positions]
4. [reuse skill: cut_openings | when: openings to be cut | provides: walls_with_openings]
5. [reuse skill: publish | when: all outputs confirmed | provides: final deliverable]

## Verification
Confirm `walls_with_openings` appears in `available_outputs` before publication. Validate all intermediate outputs (wall_solids, door_positions) are present and valid.

## Constraints / Guardrails
- Requires sequential execution of all four core operations
- `build_floor_slabs` must precede `extrude_walls` (implicit dependency)
- `split_intersections` and `weld_endpoints` must complete before `build_wall_footprints`
- `resolve_door_positions` is mandatory prerequisite for `cut_openings`
- Starting inventory must include all listed prerequisites

## Output
`walls_with_openings` ready for publication with complete dependency chain validation
