---
name: dependency-fp10-r03
description: |
  Provisional Skill: Room Floor Slab Construction Workflow
---

# Room Floor Slab Construction Workflow

## Purpose
Construct room floor slabs by preparing wall networks, resolving door positions, and tracing room boundaries.

## When to Use
When building floor slabs for rooms, requiring wall_network and room_boundaries as prerequisites.

## Inputs / Expected Context
- `wall_axes` (from `extract_wall_axes` or starting_stock)
- `assembled_plan` (from starting_stock or `stitch_sheets`)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: wall_axes available | provides: wall_network + door_positions]
2. Run `trace_rooms` using `wall_network` to produce `room_boundaries`.
3. Execute `build_floor_slabs` with `room_boundaries` as input.
4. Submit via `publish` only when `floor_slabs` are confirmed in inventory.

## Verification
Confirm `floor_slabs` are present in the confirmed inventory after execution.

## Constraints / Guardrails
- Steps must follow strict order: wall-network preparation → room tracing → slab construction.
- Reordering `split_intersections`/`weld_endpoints` voids the candidate (per public rules).
- Requires `wall_axes` and `assembled_plan` as prerequisites.
- `trace_rooms` is explicitly required to derive `room_boundaries`.

## Output
- `floor_slabs` (room floor slabs)
