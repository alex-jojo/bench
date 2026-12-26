---
name: dependency-fp10-r15
description: |
  Generate floor slabs for enclosed rooms using precomputed wall network and door positions
---

# Floor Slab Generation for Enclosed Rooms

## Purpose
Generate `floor_slabs` for enclosed rooms by leveraging precomputed wall network and door positions, ensuring room boundaries are available for slab construction.

## When to Use
When the target is `floor_slabs` and `room_boundaries` are available from prior processing, with `wall_network` and `door_positions` already prepared via reuse.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)
- `wall_network` and `door_positions` (from `wall-network-and-door-position-preparation`)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: wall network and door positions needed | provides: wall_network, door_positions]
2. **Trace enclosed rooms** (`trace_rooms`) to identify `room_boundaries` using the precomputed wall network.
3. **Build floor slabs** (`build_floor_slabs`) using the generated `room_boundaries`.

## Verification
Confirm that `floor_slabs` are present in the confirmed inventory after execution.

## Constraints / Guardrails
- Requires `room_boundaries` as input for `build_floor_slabs`; ensure `trace_rooms` completes successfully.
- `wall_network` and `door_positions` must be available before executing `trace_rooms`.
- Single-use operations; repeating steps voids the only candidate.

## Output
- `floor_slabs` (generated floor slabs for enclosed rooms)
