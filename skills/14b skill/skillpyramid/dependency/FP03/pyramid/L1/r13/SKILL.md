---
name: dependency-fp03-r13
description: |
  Wall Model Preparation Pipeline with Reused Floor Slab Workflow
---

# Wall Model Preparation Pipeline with Reused Floor Slab Workflow

## Purpose
Provide a pipeline for generating walls_with_openings by reusing a shared floor slab workflow and adding door resolution and wall cutting steps.

## When to Use
When starting with uncalibrated drawing fragments and needing to generate walls_with_openings as output, building on the shared floor slab workflow.

## Inputs / Expected Context
- Uncalibrated east/west drawing fragments (source_sheets)
- Starting_stock containing west_metric/east_metric calibration data
- Available_outputs including assembled_plan, wall_axes, split_axes, wall_network, room_boundaries

## Workflow
1. [reuse skill: calibrate-stitch-process-axes-trace-build | when: floor slab generation needed | provides: floor_slabs and room_boundaries]
2. Generate wall_solids via extrude_walls (untested in this trajectory)
3. Resolve door positions via resolve_door_positions (untested)
4. Cut openings in wall_solids via cut_openings

## Verification
Confirm presence of walls_with_openings in inventory after execution

## Constraints / Guardrails
- Requires execution of extrude_walls and resolve_door_positions after reusing the shared workflow
- Cannot be used if wall_solids or door_positions are already pre-processed
- Reuse only when starting_stock lacks pre-processed wall_network or room_boundaries

## Output
- walls_with_openings (wall solids with openings)
