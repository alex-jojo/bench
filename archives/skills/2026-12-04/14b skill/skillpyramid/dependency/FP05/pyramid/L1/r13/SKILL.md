---
name: dependency-fp05-r13
description: |
  Floor Slab Generation Workflow with Wall Network Reuse
---

# Floor Slab Generation Workflow with Wall Network Reuse

## Purpose
Generate floor slabs by leveraging a pre-prepared wall network to ensure room boundary accuracy.

## When to Use
When producing `floor_slabs` after ensuring wall geometry is assembled and calibrated.

## Inputs / Expected Context
- `east_metric` and `west_metric` (from `calibrate_east_sheet` and `calibrate_west_sheet`)
- `assembled_plan` (from `stitch_sheets`, implicitly handled by `wall-network-preparation`)
- Available tools: `trace_rooms`, `build_floor_slabs`, `publish`

## Workflow
1. Calibrate both drawing fragments using `calibrate_east_sheet` and `calibrate_west_sheet`
2. [reuse skill: wall-network-preparation | when: wall geometry assembly | provides: wall_network]
3. Trace enclosed rooms to generate `room_boundaries` using `trace_rooms`
4. Build floor slabs using room boundaries via `build_floor_slabs`
5. Submit via `publish` only when `floor_slabs` is in the inventory

## Verification
Confirm `floor_slabs` is present in available_outputs before executing `publish`

## Constraints / Guardrails
- `wall_network` must be fully generated before `trace_rooms` is executed
- Cannot rerun `wall-network-preparation` after completion (single-use processing)
- Requires valid `assembled_plan` with aligned fragments (handled by `wall-network-preparation`)

## Output
`floor_slabs` (generated using room boundaries derived from a connected wall network)
