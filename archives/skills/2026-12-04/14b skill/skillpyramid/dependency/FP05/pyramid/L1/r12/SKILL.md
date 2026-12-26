---
name: dependency-fp05-r12
description: |
  Floor Slab Generation Workflow (with wall network reuse)
---

# Floor Slab Generation Workflow (with wall network reuse)

## Purpose
Generate floor slabs for enclosed rooms using a pre-prepared connected wall network.

## When to Use
When delivering floor slabs (`floor_slabs`) and the `assembled_plan` is available with calibrated fragments.

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `east_metric` and `west_metric` (from calibration steps)
- [reuse skill: wall-network-preparation | when: assembled_plan available | provides: connected wall geometry]

## Workflow
1. Reuse [reuse skill: wall-network-preparation | when: assembled_plan available | provides: connected wall geometry] to generate `wall_network`
2. Construct wall footprints using `build_wall_footprints`
3. Identify room boundaries with `trace_rooms`
4. Generate floor slabs via `build_floor_slabs`

## Verification
Confirm `floor_slabs` is present in available_outputs and `wall_network` was successfully generated before execution

## Constraints / Guardrails
- Requires completed `wall_network` from wall-network-preparation
- Cannot bypass `trace_rooms` unless `room_boundaries` are explicitly confirmed in starting_stock
- Must follow sequential dependency: wall network → footprints → room boundaries → slabs

## Output
`floor_slabs` (room floor geometry aligned with connected wall network)
