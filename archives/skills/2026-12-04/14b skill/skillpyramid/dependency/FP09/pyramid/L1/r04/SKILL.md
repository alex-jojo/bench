---
name: dependency-fp09-r04
description: |
  Extrude Walls Before Cutting Openings (Delegates Structural Base Setup)
---

# Extrude Walls Before Cutting Openings

## Purpose
Generate wall solids with openings by first establishing a structural base through delegated calibration and axis processing, then extruding walls and cutting scheduled openings.

## When to Use
When producing `walls_with_openings` requires a validated structural base (via `process-structural-axes`) and subsequent wall geometry operations.

## Inputs / Expected Context
- `door_positions` (from starting stock, confirming scheduled openings exist)
- `wall_footprints` (produced by `build_wall_footprints`)

## Workflow
[reuse skill: process-structural-axes | when: structural base ready | provides: processed axes and assembled plan]
1. Use `build_wall_footprints` to generate wall footprints (already present in starting stock).
2. Run `extrude_walls` using `wall_footprints` to produce `wall_solids`.
3. Execute `cut_openings` on `wall_solids` to create `walls_with_openings`.

## Verification
Confirm `walls_with_openings` is present in inventory and `split_axes` from the reused skill is validated.

## Constraints / Guardrails
- Must complete `process-structural-axes` before initiating wall extrusion.
- Repeating calibration or stitching steps after structural base setup voids the candidate.

## Output
`walls_with_openings` (wall solids with scheduled openings)
