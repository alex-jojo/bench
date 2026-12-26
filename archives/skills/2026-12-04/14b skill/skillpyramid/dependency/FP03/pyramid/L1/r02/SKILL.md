---
name: dependency-fp03-r02
description: |
  Provisional Skill for Instance FP03 with Reuse of Floor Slab Workflow
---

# Provisional Skill for Instance FP03

## Purpose
Generate complete_model deliverable by reusing standardized floor_slab workflow and completing wall openings.

## When to Use
When completing the `complete_model` deliverable and requiring both `floor_slabs` and `walls_with_openings` in confirmed inventory.

## Inputs / Expected Context
- Starting_stock containing west_metric/east_metric calibration data
- Available_outputs including assembled_plan, wall_axes, split_axes, wall_network, room_boundaries
- Prior completion of wall_solids through extrude_walls and cut_openings

## Workflow
1. [reuse skill: calibrate-stitch-process-axes-trace-build | when: generating floor slabs | provides: floor_slabs and room_boundaries]
2. Extrude walls to create wall_solids (extrude_walls)
3. Cut openings in walls (cut_openings)
4. Publish complete_model (publish)

## Verification
Confirm presence of both floor_slabs (from reused workflow) and walls_with_openings (from cut_openings) in inventory before publishing

## Constraints / Guardrails
- Requires prior wall_solids generation through extrude_walls
- Cannot be used if wall_network or room_boundaries are already precomputed
- Only applicable when starting_stock lacks pre-processed floor_slabs

## Output
- complete_model deliverable with validated floor_slabs and walls_with_openings
