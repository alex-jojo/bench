---
name: plan-preparation-workflow
description: |
  Prepare foundational plan data for room and wall modeling
---

# Plan Preparation Workflow

## Purpose
Generate essential plan data (assembled_plan, split_axes, wall_network, room_boundaries) by calibrating fragments, assembling plans, processing axes, and defining room boundaries

## When to Use
When foundational plan data is required before executing task-specific operations like door positioning, floor slabs, or wall openings

## Inputs / Expected Context
- Starting stock with at least one calibrated fragment (east_metric/west_metric)
- Unassembled drawing fragments (source_sheets)
- No prior wall network or room boundaries

## Workflow
1. Stitch drawing fragments into a common frame using `stitch_sheets` → produces `assembled_plan`
2. Calibrate east and west fragments: 
   - [reuse skill: calibrate-east-sheet | when: east fragment needs calibration | provides: east_metric]
   - [reuse skill: calibrate-west-sheet | when: west fragment needs calibration | provides: west_metric]
3. Extract wall axes across the plan using `extract_wall_axes` → produces `wall_axes`
4. Split axes at crossings and junctions using `split_intersections` → produces `split_axes`
5. Join coincident endpoints into a wall network using `weld_endpoints` → produces `wall_network`
6. Identify enclosed rooms and their boundaries using `trace_rooms` → produces `room_boundaries`

## Verification
Confirm presence of:
- `assembled_plan` (from stitch_sheets)
- `split_axes` (from split_intersections)
- `wall_network` (from weld_endpoints)
- `room_boundaries` (from trace_rooms)

## Constraints / Guardrails
- Requires at least one calibrated fragment (east_metric or west_metric) in starting_stock
- Must execute in sequential order: stitching → calibration → axis extraction → splitting → welding → room tracing
- Fails if any calibration step produces invalid metrics
- Cannot be reused if all required outputs already exist in inventory

## Output
Foundational plan data artifacts:
- Assembled plan (`assembled_plan`)
- Processed wall axes (`split_axes`)
- Connected wall network (`wall_network`)
- Enclosed room boundaries (`room_boundaries`)
