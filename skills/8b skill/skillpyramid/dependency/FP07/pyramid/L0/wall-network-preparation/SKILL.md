---
name: wall-network-preparation
description: |
  Prepare a coherent wall network and room boundaries by splitting intersections, welding endpoints, building wall footprints, and tracing rooms.
---

# Wall Network Preparation

## Purpose
Create a coherent wall network and room boundaries by executing a sequence of geometric operations on fragmented plans.

## When to Use
After assembling fragmented sheets and extracting wall axes, when wall network and room boundaries are required as prerequisites for further processing.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- `split_axes` (from splitting intersections)
- `wall_network` (from welding endpoints)

## Workflow
1. **Split Intersections**: Use `split_intersections` to divide wall axes at crossings and junctions, producing `split_axes`.
2. **Weld Endpoints**: Apply `weld_endpoints` to join coincident endpoints, forming a continuous `wall_network`.
3. **Build Wall Footprints**: Execute `build_wall_footprints` to generate 2D wall footprints based on the network.
4. **Trace Rooms**: Run `trace_rooms` to identify enclosed rooms and their boundaries from the footprints.

## Verification
Confirm the presence of `split_axes`, `wall_network`, `wall_footprints`, and `room_boundaries` in the inventory after execution.

## Constraints / Guardrails
- Must be executed in the specified order; skipping any step voids the network.
- Requires `assembled_plan` and `wall_axes` as foundational inputs.
- Cannot be used independently of downstream tasks requiring room boundaries.

## Output
- `split_axes` (split wall axes)
- `wall_network` (coherent wall structure)
- `wall_footprints` (2D wall representations)
- `room_boundaries` (defined room enclosures)

[reuse skill: wall-network-preparation | when: wall-network-preparation required | provides: foundational wall network and room boundaries]
