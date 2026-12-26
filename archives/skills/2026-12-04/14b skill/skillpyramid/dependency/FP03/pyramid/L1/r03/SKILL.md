---
name: dependency-fp03-r03
description: |
  Door Position Resolution Workflow with Shared Calibration Pipeline
---

# Door Position Resolution Workflow

## Purpose
Resolve door positions by reusing a pre-established calibration and wall processing pipeline, then locating openings in model coordinates.

## When to Use
When door_positions are required as output and the calibration/stitching/axis-processing pipeline has already been executed.

## Inputs / Expected Context
- door_schedule (list of openings to locate)
- assembled_plan (from stitch_sheets)
- wall_network (from weld_endpoints)

## Workflow
[reuse skill: calibrate-stitch-process-axes-trace-build | when: generating door positions | provides: floor_slabs and room_boundaries]
Resolve door positions using the pre-processed wall network and room boundaries (resolve_door_positions)

## Verification
Confirm presence of door_positions in inventory after execution

## Constraints / Guardrails
- Requires prior execution of calibrate-stitch-process-axes-trace-build
- Cannot be used if wall_solids or metric_mosaic are required in the workflow
- Only applicable when door_schedule is explicitly provided as input

## Output
- door_positions (coordinates of scheduled openings)
