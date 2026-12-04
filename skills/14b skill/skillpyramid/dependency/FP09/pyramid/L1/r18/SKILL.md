---
name: dependency-fp09-r18
description: |
  Provisional Skill: Floor and Wall Construction with Openings
---

# Floor and Wall Construction with Openings

## Purpose
Build floor slabs and generate walls with scheduled openings using a preprocessed structural base.

## When to Use
When starting from `assembled_plan`, `wall_network`, and `room_boundaries` to deliver `walls_with_openings` and `floor_slabs` as final outputs.

## Inputs / Expected Context
- `wall_network` and `room_boundaries` (structural topology data)
- `door_positions` (from prior scheduling)

## Workflow
1. [reuse skill: process-structural-axes | when: structural base required | provides: processed axes and assembled plan]
2. Generate full-height wall solids using `extrude_walls` with `split_axes` as input.
3. Resolve door positions in model coordinates via `resolve_door_positions`.
4. Cut scheduled openings in wall solids using `cut_openings` to produce `walls_with_openings`.
5. Build room floor slabs using `build_floor_slabs`.

## Verification
Confirm presence of `walls_with_openings` and `floor_slabs` in inventory, and validate that all openings align with `door_positions`.

## Constraints / Guardrails
- Requires prior completion of `process-structural-axes` to ensure valid `split_axes`.
- Cannot proceed without `wall_network` and `room_boundaries` for structural alignment.
- Repeating `extrude_walls` or `cut_openings` after this operation voids the candidate.

## Output
`walls_with_openings` (walls with openings) and `floor_slabs` (room floor slabs)
