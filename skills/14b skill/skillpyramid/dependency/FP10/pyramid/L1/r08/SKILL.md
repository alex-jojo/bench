---
name: dependency-fp10-r08
description: |
  Provisional Skill for Instance FP10-R08 with Reused Wall Network Preparation
---

# Provisional Skill for Instance FP10-R08

## Purpose
Generate wall solids with openings by reusing pre-prepared wall network and door positions, then applying extrusion and cutting operations.

## When to Use
When producing `walls_with_openings` from `wall_solids` and `door_positions` after wall network and door position preparation has been completed.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)
- `wall_network` and `door_positions` (from `wall-network-and-door-position-preparation`)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: preparing wall network and door positions | provides: wall_network and door_positions]
2. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.
3. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to finalize `walls_with_openings`.

## Verification
Confirm that `walls_with_openings` is present in the confirmed inventory after execution.

## Constraints / Guardrails
- Reuse of `wall-network-and-door-position-preparation` must occur before `extrude_walls`.
- Single-use operations; repeating steps voids the only candidate.
- Requires `assembled_plan` and `wall_axes` as prerequisites for the reused skill.

## Output
- `walls_with_openings` (wall solids with openings)
