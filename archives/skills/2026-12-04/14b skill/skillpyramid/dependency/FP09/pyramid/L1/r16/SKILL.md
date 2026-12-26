---
name: dependency-fp09-r16
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

# Provisional Skill: Floor-Plan Model Assembly

## Purpose
Provisional workflow for assembling floor-plan models with structural dependencies, delegating foundational plan assembly to a shared structural axes processing operation.

## When to Use
When assembling floor-plan models requiring wall networks, door positioning, and room boundaries, with `assembled_plan` and `split_axes` already prepared via the shared structural axes processing operation.

## Inputs / Expected Context
- `east_metric` and `west_metric` (from prior calibration of drawing fragments)
- [reuse skill: process-structural-axes | when: structural axes processing required | provides: assembled plan and split axes]

## Workflow
1. [reuse skill: process-structural-axes | when: structural axes processing required | provides: assembled plan and split axes]
2. Generate wall network via `weld_endpoints` to connect wall elements.
3. Resolve door positions using `resolve_door_positions` to define opening locations.
4. Trace enclosed rooms with `trace_rooms` to establish boundaries for flooring.
5. Build wall footprints using `build_wall_footprints`, then extrude walls via `extrude_walls`.
6. Cut scheduled openings in wall solids using `cut_openings` after defining door positions.
7. Construct floor slabs with `build_floor_slabs` based on room boundaries.

## Verification
Confirm presence of `floor_slabs` and `walls_with_openings` in inventory, with `wall_network` validated as connected and `room_boundaries` aligned with floor geometry.

## Constraints / Guardrails
- This operation must follow the structural axes processing operation (`process-structural-axes`) and its output artifacts.
- Repeating calibration or stitching steps after the structural axes processing operation voids the candidate.

## Output
`floor_slabs` and `walls_with_openings` (complete floor-plan model with structural elements)
