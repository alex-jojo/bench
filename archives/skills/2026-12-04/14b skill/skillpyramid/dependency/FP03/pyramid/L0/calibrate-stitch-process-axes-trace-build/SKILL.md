---
name: calibrate-stitch-process-axes-trace-build
description: |
  Generate floor slabs and room boundaries from calibrated fragments and processed wall axes
---

# Calibrate-Stitch-Process-Axes-Trace-Build Workflow

## Purpose
Provide a reusable atomic workflow for calibrating drawing fragments, stitching them into a plan, extracting/process wall axes, tracing rooms, and building floor slabs.

## When to Use
When starting with uncalibrated drawing fragments (east/west sheets) and needing to generate floor_slabs and room_boundaries as core outputs for model completion.

## Inputs / Expected Context
- Uncalibrated east/west drawing fragments (source_sheets)
- Starting_stock containing west_metric/east_metric calibration data
- Available_outputs including assembled_plan, wall_axes, split_axes, wall_network, room_boundaries

## Workflow
[reuse skill: calibrate-stitch-process-axes-trace-build | when: calibration needed | provides: floor_slabs and room_boundaries]
1. Calibrate east fragment (calibrate_east_sheet)
2. Calibrate west fragment (calibrate_west_sheet)
3. Stitch fragments into common frame (stitch_sheets)
4. Extract wall axes from assembled plan (extract_wall_axes)
5. Split axes at intersections (split_intersections)
6. Weld endpoints into wall network (weld_endpoints)
7. Trace enclosed rooms to define boundaries (trace_rooms)
8. Build floor slabs using room boundaries (build_floor_slabs)

## Verification
Confirm presence of both floor_slabs and room_boundaries in inventory after execution

## Constraints / Guardrails
- This capability is strictly narrower than skills requiring additional steps like door position resolution or wall extrusion
- Cannot be used if wall_solids or door_positions are already required in the workflow
- Reuse only when starting_stock lacks pre-processed wall_network or room_boundaries

## Output
- floor_slabs (room floor geometry)
- room_boundaries (enclosed space definitions)
