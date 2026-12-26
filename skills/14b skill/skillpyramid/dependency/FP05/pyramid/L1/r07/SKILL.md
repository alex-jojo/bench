---
name: dependency-fp05-r07
description: |
  Floor Slab Construction Workflow with Wall Network Prerequisite
---

# Floor Slab Construction Workflow with Wall Network Prerequisite

## Purpose
Generate structurally accurate floor slabs by calibrating drawing fragments, extracting wall axes, and reusing a validated wall network construction process as a prerequisite for room boundary tracing.

## When to Use
When delivering `floor_slabs` after calibrating drawing fragments and extracting wall axes. Requires a connected wall network for room boundary derivation.

## Inputs / Expected Context
- `calibrate_east_sheet` and `calibrate_west_sheet` outputs (east_metric, west_metric)
- `stitch_sheets` output (assembled_plan)
- `extract_wall_axes` output (wall_axes)

## Workflow
1. Calibrate east/west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch into an assembled plan (`stitch_sheets`)
2. Extract wall axes (`extract_wall_axes`) to define structural boundaries
3. [reuse skill: wall-network-construction | when: wall axes extracted | provides: connected wall network] to derive `wall_network` as a prerequisite for room boundary tracing
4. Trace rooms using `trace_rooms` to generate `room_boundaries`
5. Build floor slabs using `build_floor_slabs`

## Verification
Confirm `floor_slabs` is present in available_outputs and `wall_network` is validated as a continuous structural framework before room boundary tracing.

## Constraints / Guardrails
- Must follow `extract_wall_axes` → [reuse wall-network-construction] → `trace_rooms` → `build_floor_slabs` order
- Cannot reuse incomplete `wall_axes` inputs for wall network construction
- Output `floor_slabs` is irreversibly consumed by downstream operations

## Output
`floor_slabs` - Structurally accurate floor slabs derived from validated room boundaries
