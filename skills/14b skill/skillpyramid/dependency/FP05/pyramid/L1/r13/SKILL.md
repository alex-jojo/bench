---
name: dependency-fp05-r13
description: |
  Floor Slab Delivery Workflow with Wall Network Reuse
---

# Floor Slab Delivery Workflow with Wall Network Reuse

## Purpose
Deliver floor slabs (`floor_slabs`) by reusing a preconstructed wall network to trace room boundaries as a prerequisite.

## When to Use
When calibrating drawing fragments, stitching them, extracting wall axes, and requiring room boundaries for floor slab generation. Fails if `trace_rooms` is omitted or `room_boundaries` are missing.

## Inputs / Expected Context
- `east_metric` and `west_metric` (from `calibrate_east_sheet` and `calibrate_west_sheet`)
- `assembled_plan` (from `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes`)
- `wall_network` (from `wall-network-construction`)

## Workflow
1. Calibrate both drawing fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.
2. Stitch fragments into `assembled_plan` using `stitch_sheets`.
3. Extract wall axes (`extract_wall_axes`) to generate `wall_axes`.
4. [reuse skill: wall-network-construction | when: wall_axes available | provides: wall_network]
5. **Trace enclosed rooms** (`trace_rooms`) using `wall_network` to obtain `room_boundaries`, which is a prerequisite for building floor slabs.
6. Use `build_floor_slabs` with `room_boundaries` to produce the required `floor_slabs`.

## Verification
Confirm `floor_slabs` are in available_outputs and `room_boundaries` were successfully generated via `trace_rooms`.

## Constraints / Guardrails
- `room_boundaries` must be explicitly generated via `trace_rooms`; cannot assume presence in `starting_stock`.
- `wall_network` must be constructed via `wall-network-construction` before `trace_rooms` is invoked.
- Failure to execute `trace_rooms` results in missing `room_boundaries`, preventing `build_floor_slabs`.

## Output
`floor_slabs` - Final deliverable for room floor slabs, dependent on validated `room_boundaries`.
