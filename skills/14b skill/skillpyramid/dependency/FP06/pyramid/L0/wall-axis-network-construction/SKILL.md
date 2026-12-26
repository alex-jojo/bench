---
name: wall-axis-network-construction
description: |
  Construct a connected wall axis network from plan geometry
---

# Wall Axis Network Construction

## Purpose
Generate a topologically connected wall network by processing wall axes and resolving intersections

## When to Use
When preparing wall geometry for extrusion, door positioning, or room boundary identification

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)

## Workflow
1. Extract wall axes across the plan using `extract_wall_axes`
2. Split axes at crossings and junctions using `split_intersections`
3. Join coincident endpoints into a wall network using `weld_endpoints`

## Verification
Confirm `wall_network` is present in inventory after execution

## Constraints / Guardrails
- Cannot be repeated once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must precede operations requiring connected wall topology
- `metric_mosaic` must be available in inventory for axis calibration

## Output
`wall_network` (connected wall axis system)
