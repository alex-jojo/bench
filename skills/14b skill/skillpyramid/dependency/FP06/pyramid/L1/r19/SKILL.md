---
name: dependency-fp06-r19
description: |
  Provisional Skill for Floor Slab Delivery (Instance FP06)
---

# Provisional Skill for Floor Slab Delivery (Instance FP06)

## Purpose
Deliver floor slabs for enclosed rooms by ensuring wall network construction is completed before generating slabs.

## When to Use
When the target is to deliver floor slabs (`required_output: floor_slabs`) and wall network construction is not already confirmed in inventory.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)

## Workflow
1. [reuse skill: wall-axis-network-construction | when: wall geometry requires network topology | provides: connected wall network]
2. After `trace_rooms` (producing `room_boundaries`), invoke `build_floor_slabs` to generate `floor_slabs`
3. Confirm `floor_slabs` is in inventory before using `publish`

## Verification
Confirm `floor_slabs` is present in inventory after execution

## Constraints / Guardrails
- Cannot be repeated once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must precede `publish` operation
- `wall_network` must be available before `trace_rooms`

## Output
`floor_slabs` (room-specific floor slab geometry)
