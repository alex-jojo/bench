---
name: wall-network-calibration-and-construction
description: |
  Construct a wall network by calibrating fragments, stitching sheets, splitting intersections, and welding endpoints.
---

### Wall Network Calibration and Construction

## Purpose
Create a coherent wall network from fragmented drawings through calibration, assembly, and geometric processing.

## When to Use
After calibrating east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and assembling the plan (`stitch_sheets`). Required before resolving door positions or tracing rooms.

## Inputs / Expected Context
- `east_metric` and `west_metric` from fragment calibration
- Assembled plan (`assembled_plan`) from sheet registration
- Wall axes (`wall_axes`) for intersection analysis

## Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: fragments calibrated | provides: metric alignment]
2. [reuse skill: wall-network-calibration-and-construction | when: sheets registered | provides: plan assembly]
3. [reuse skill: wall-network-calibration-and-construction | when: axes analyzed | provides: intersection splitting]
4. [reuse skill: wall-network-calibration-and-construction | when: endpoints identified | provides: network welding]

## Verification
Confirm presence of `split_axes` and `wall_network` in inventory after execution.

## Constraints / Guardrails
- Requires calibrated fragments and assembled plan as prerequisites
- Cannot be applied to non-fragmented drawings
- Must precede door resolution and room tracing operations

## Output
`wall_network` for subsequent door positioning and room boundary analysis
