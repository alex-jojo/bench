---
name: trace-rooms-for-room-boundaries
description: |
  Trace enclosed rooms to generate room boundaries from a wall network.
---

# Trace Rooms for Room Boundaries

## Purpose
Identify enclosed rooms and their boundaries using a processed wall network to prepare for floor slab construction.

## When to Use
When a wall network (`wall_network`) is available and room boundaries (`room_boundaries`) are required as input for `build_floor_slabs`.

## Inputs / Expected Context
- Confirmed `wall_network` from prior wall processing steps (e.g., `weld_endpoints`).

## Workflow
1. Execute `trace_rooms` using the available `wall_network` to generate `room_boundaries`.

## Verification
Confirm `room_boundaries` is present in the inventory after execution.

## Constraints / Guardrails
- Repeating `trace_rooms` on the same `wall_network` voids the candidate.
- Requires a valid `wall_network` input; invalid geometry may produce incomplete or incorrect boundaries.

## Output
`room_boundaries` artifact required for floor slab construction.

[reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries]
