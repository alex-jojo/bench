---
name: dependency-fp03-r01
description: |
  **Provisional Skill:**
---

The trajectory establishes a sequence of processing steps required to generate `floor_slabs` for enclosed rooms, including calibrating fragments (`calibrate_west_sheet`), stitching sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), welding endpoints (`weld_endpoints`), tracing rooms (`trace_rooms`), and finally building floor slabs (`build_floor_slabs`). The final `publish` action confirms the deliverable was accepted (`task_success`: true).

# Resolve Floor Slabs

## Purpose
Generate floor slabs for enclosed rooms using calibrated fragments, wall network data, and room boundaries.

## When to Use
When wall network, room boundaries, and calibrated sheets are available to construct floor slabs.

## Inputs / Expected Context
- wall_network: Joined wall endpoints for structural continuity
- room_boundaries: Enclosed room boundaries from tracing
- calibrated_sheets: Stitched and calibrated plan fragments

## Workflow
1. Calibrate west sheet fragment using `calibrate_west_sheet`
2. Stitch calibrated fragments into a unified plan using `stitch_sheets`
3. Extract wall axes from the plan using `extract_wall_axes`
4. Split intersection axes for precise alignment using `split_intersections`
5. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
6. Weld coincident endpoints into a coherent wall network using `weld_endpoints`
7. Trace room boundaries from the wall network using `trace_rooms`
8. Build floor slabs using `build_floor_slabs`
9. Confirm final output with `publish`

## Verification
Check that `floor_slabs` is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires calibrated sheets and wall network for structural integrity
- Door positioning depends on availability of wall_axes and split_axes
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_solids context

## Output
floor_slabs: Constructed floor slabs for enclosed rooms using calibrated plan data
