---
name: dependency-fp09-r12
description: |
  Resolve door positions using a preconstructed wall network
---

### Door Position Resolution via Wall Network

## Purpose
Determine the precise locations of scheduled openings using an established wall network.

## When to Use
After a wall network has been constructed and calibrated, requiring door position analysis.

## Inputs / Expected Context
- `wall_network` from network construction
- `assembled_plan` for spatial reference
- `room_boundaries` for contextual validation

## Workflow
[reuse skill: wall-network-calibration-and-construction | when: wall network needed | provides: wall_network]
resolve_door_positions

## Verification
Confirm presence of `door_positions` in inventory after execution.

## Constraints / Guardrails
- Requires complete wall network as prerequisite
- Cannot operate without prior calibration and assembly
- Must align with room boundaries for accurate placement

## Output
`door_positions` for subsequent room tracing and slab construction
