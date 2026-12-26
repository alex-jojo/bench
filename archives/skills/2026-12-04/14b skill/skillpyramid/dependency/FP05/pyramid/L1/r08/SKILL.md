---
name: dependency-fp05-r08
description: |
  Wall Opening Preparation Workflow with Reused Wall Network
---

# Wall Opening Preparation Workflow with Reused Wall Network

## Purpose
Prepare wall geometry for scheduled openings by generating connected wall network, extruding walls, and cutting openings using door positions.

## When to Use
When finalizing floor-plan models requiring door openings after wall network preparation is complete.

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `east_metric` and `west_metric` (from calibration steps)
- `door_positions` (from `resolve_door_positions`)
- [reuse skill: wall-network-preparation | when: assembling wall geometry | provides: connected wall network (`wall_network`)]

## Workflow
1. Reuse `wall-network-preparation` to generate connected wall network (`wall_network`)
2. Extrude wall network into full-height solids using `extrude_walls`
3. Resolve door positions in model coordinates via `resolve_door_positions`
4. Cut openings in wall solids using `cut_openings` with `door_positions`

## Verification
Confirm `walls_with_openings` is present in available_outputs after execution

## Constraints / Guardrails
- Requires completed `wall_network` from wall-network-preparation before execution
- Cannot bypass `extrude_walls` even if `wall_axes` exist in starting_stock
- Must execute `cut_openings` after both `extrude_walls` and `resolve_door_positions`

## Output
`walls_with_openings` (wall solids with scheduled openings ready for final model export)
