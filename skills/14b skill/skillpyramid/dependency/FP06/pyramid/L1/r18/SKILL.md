---
name: dependency-fp06-r18
description: |
  Provisional Skill: Wall Model Construction Sequence with Reuse
---

# Wall Model Construction Sequence with Reuse

## Purpose
Deliver walls with scheduled openings (target: `walls_with_openings`) by reusing the shared wall network construction capability and executing task-specific steps.

## When to Use
When wall geometry requires connected topology for openings and extrusion, but the foundational network is not precomputed.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)

## Workflow
1. [reuse skill: wall-axis-network-construction | when: preparing wall geometry | provides: connected wall network]
2. Generate full-height wall solids using `extrude_walls`
3. Cut scheduled openings in the wall solids using `cut_openings`

## Verification
Confirm `walls_with_openings` is present in inventory after execution

## Constraints / Guardrails
- Cannot be repeated once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must precede operations requiring connected wall topology
- Depends on successful completion of wall-axis-network-construction

## Output
`walls_with_openings` (wall solids with openings)
