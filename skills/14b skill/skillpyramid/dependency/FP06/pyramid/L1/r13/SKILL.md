---
name: dependency-fp06-r13
description: |
  Resolve Door Positions with Wall Network Prerequisite
---

# Resolve Door Positions with Wall Network Prerequisite

## Purpose
Generate door positions for publication by ensuring wall network construction is complete before resolving door placements.

## When to Use
When preparing to publish a model requiring door positions, after wall network construction but before final model assembly.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)
- `wall_solids` (generated via extrude_walls)

## Workflow
1. [reuse skill: wall-axis-network-construction | when: preparing wall network | provides: wall_network]
2. Generate full-height wall solids using `extrude_walls`
3. Resolve door positions using `resolve_door_positions`
4. Export final model via `publish` after confirming `door_positions` is available

## Verification
Confirm `door_positions` is present in inventory before executing `publish`

## Constraints / Guardrails
- Requires valid `assembled_plan` with calibrated geometry
- Cannot be repeated once completed (single-use processing)
- `resolve_door_positions` must execute after `wall_solids` are confirmed
- Publication fails without `door_positions` in inventory

## Output
`door_positions` (model coordinates for scheduled openings)
