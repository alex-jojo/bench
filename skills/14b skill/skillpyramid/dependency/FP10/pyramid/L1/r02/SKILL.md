---
name: dependency-fp10-r02
description: |
  Cut openings in wall solids to achieve target output with prerequisite wall network preparation.
---

# Cut Openings in Wall Solids with Prerequisite Preparation

## Purpose
Generate `walls_with_openings` by cutting openings in wall solids, with a prerequisite reuse of the wall network and door position preparation workflow.

## When to Use
When generating `walls_with_openings` and when the wall network and door positions are required as prerequisites for subsequent operations.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: wall network and door positions needed | provides: wall_network and door_positions]
2. **Extrude walls** (`extrude_walls`) to produce `wall_solids` from `wall_axes`.
3. **Cut openings** (`cut_openings`) to generate `walls_with_openings` from `wall_solids`.

## Verification
Confirm that `walls_with_openings` is present in the confirmed inventory after execution.

## Constraints / Guardrails
- Reuse of wall-network-and-door-position-preparation must occur before `extrude_walls`.
- Steps must be executed in sequence; reordering voids the candidate.
- Single-use operations; repeating steps voids the only candidate.

## Output
- `walls_with_openings` (wall solids with openings)
