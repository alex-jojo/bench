---
name: generate-room-boundaries
description: |
  Generate room boundaries from wall network topology
---

# Generate Room Boundaries

## Purpose
Create room boundary definitions by processing wall network geometry through axis splitting, endpoint welding, and room tracing.

## When to Use
When room boundaries are required for floor slabs, door positioning, or wall extrusion workflows, particularly after wall network topology is established.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_axes` (from extract_wall_axes)
- `split_axes` (from split_intersections)
- Valid wall network topology in starting_stock

## Workflow
1. Split wall axes at intersections using `split_intersections`
2. Weld coincident endpoints into continuous wall segments using `weld_endpoints`
3. Trace enclosed rooms from the processed wall network using `trace_rooms`

## Verification
Confirm `room_boundaries` exists in inventory after execution

## Constraints / Guardrails
- Requires valid non-intersecting wall network geometry
- Fails if wall topology contains gaps or self-intersections
- Cannot proceed without confirmed `split_axes` output
- Depends on `assembled_plan` for spatial context

## Output
`room_boundaries` containing polygon definitions for all enclosed rooms in the plan
