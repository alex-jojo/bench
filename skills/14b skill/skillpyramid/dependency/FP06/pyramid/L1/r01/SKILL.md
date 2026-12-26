---
name: dependency-fp06-r01
description: |
  Provisional Skill: Door Position Workflow
---

# Door Position Workflow

## Purpose
Deliver door positions in model coordinates (`door_positions`) by calibrating geometry, constructing wall networks, and resolving door placements

## When to Use
When finalizing door coordinates for publication after wall network construction

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `source_sheets` (from starting_stock)
- `metric_mosaic` (from calibrate_mosaic or starting_stock)

## Workflow
1. Calibrate the assembled drawing using `calibrate_mosaic` to establish metric reference
2. [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall network]
3. Resolve door positions using `resolve_door_positions` with processed geometry
4. Publish once `door_positions` is confirmed in inventory

## Verification
Confirm `door_positions` is present in inventory after execution

## Constraints / Guardrails
- Cannot be repeated once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must follow wall-axis-network-construction completion
- `metric_mosaic` must be available in inventory for axis calibration

## Output
`door_positions` (model-coordinate door placements)
