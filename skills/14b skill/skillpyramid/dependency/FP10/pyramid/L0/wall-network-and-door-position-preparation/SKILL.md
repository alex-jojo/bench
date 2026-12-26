---
name: wall-network-and-door-position-preparation
description: |
  Prepare wall network and resolve door positions for room boundaries and wall geometries.
---

# Wall Network and Door Position Preparation

## Purpose
Provide a reusable workflow to generate a connected wall network and resolve door positions in model coordinates, serving as a prerequisite for room boundary detection, floor slab construction, and wall opening operations.

## When to Use
When generating room boundaries, door positions, or wall geometries, and when the wall network and door positions are required as prerequisites for subsequent operations.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)

## Workflow
1. **Extract wall axes** (`extract_wall_axes`) to define structural boundaries.
2. **Split axes at intersections** (`split_intersections`) to refine geometry.
3. **Weld endpoints into a wall network** (`weld_endpoints`) to form continuous walls.
4. **Resolve door positions** (`resolve_door_positions`) using the finalized wall network.
[reuse skill: wall-network-and-door-position-preparation | when: wall network and door positions required | provides: connected wall network and resolved door positions]

## Verification
Confirm that `wall_network` and `door_positions` are present in the confirmed inventory after execution.

## Constraints / Guardrails
- Steps must be executed in sequence; reordering voids the candidate.
- Single-use operations; repeating steps voids the only candidate.
- Requires `assembled_plan` and `wall_axes` as prerequisites.

## Output
- `wall_network` (connected wall structure)
- `door_positions` (model-coordinate door placements)
