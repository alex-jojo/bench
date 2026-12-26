---
name: dependency-fp09-r10
description: |
  Provisional Skill: **Extrude Walls and Resolve Openings Before Cutting**
---

# Extrude Walls and Resolve Openings Before Cutting

## Purpose
Generate wall solids with openings by extruding walls, resolving door positions, and cutting scheduled openings, after structural base preparation.

## When to Use
When the structural base (`assembled_plan`, `split_axes`) is ready and `wall_network` is available, to produce `walls_with_openings` for downstream construction.

## Inputs / Expected Context
- `wall_network` (from welding endpoints)
- `east_metric` and `west_metric` (from prior calibration of drawing fragments)
- [reuse skill: process-structural-axes | when: structural base preparation | provides: assembled plan and processed axes]

## Workflow
1. [reuse skill: process-structural-axes | when: structural base preparation | provides: assembled plan and processed axes]
2. Generate full-height wall solids using `extrude_walls` to produce `wall_solids`.
3. Locate scheduled openings in model coordinates using `resolve_door_positions` to generate `door_positions`.
4. Cut openings in wall solids using `cut_openings` to produce `walls_with_openings`.

## Verification
Confirm `walls_with_openings` is present in the inventory and `wall_solids`/`door_positions` are validated as correctly processed.

## Constraints / Guardrails
- This operation must follow structural base preparation (`process-structural-axes`) and require `wall_network` as input.
- Repeating calibration or stitching steps after this operation voids the candidate.

## Output
`walls_with_openings` (wall solids with scheduled openings)
