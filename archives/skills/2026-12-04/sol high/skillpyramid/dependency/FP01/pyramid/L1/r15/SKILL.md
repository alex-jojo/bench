---
name: dependency-fp01-r15
description: |
  Use R15’s supplied wall axes for FP01 room-floor work orders without mistaking successful wall processing for a completed floor deliverable.
---

# FP01 Room-Floor Work Orders

## Purpose
Reuse the supplied wall axes and distinguish the wall-processing sequence demonstrated in R15 from the unverified path to the floor deliverable.

## When to Use
Use for FP01 room-floor orders with supplied `wall_axes`, especially when `metric_mosaic` is absent.

## Inputs / Expected Context
The requested floor deliverable, `starting_stock`, subsequent receipts, and established prerequisites for any proposed processing. `floor_slabs` is required for publication; R15 did not establish whether it is sufficient on its own.

## Workflow
1. Choose the next candidate action based on the floor deliverable, not simply on which wall-processing step comes next. Identify the proposed operation’s output and established inputs, or the full acceptance artifact set if proposing `publish`.

   [reuse skill: gate-actions-on-confirmed-inventory | when: before each work-order action and after its receipt | provides: confirmed inventory and a decision to proceed, skip, or hold]

2. Reuse the supplied `wall_axes`. In R15 steps 1–5, `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, and `resolve_door_positions` succeeded in that order. They produced `split_axes`, `wall_network`, `wall_footprints`, `wall_solids`, and `door_positions`, respectively. `metric_mosaic` was absent throughout.
3. Treat `trace_rooms` followed by `build_floor_slabs` as a provisional path suggested by the tool descriptions. Establish the required inputs before proposing either operation; R15 tried neither.

## Verification
In R15 step 6, publication was rejected and the order ended without voiding the candidate. The last confirmed inventory contained `wall_solids` and `door_positions` but neither `room_boundaries` nor the required `floor_slabs`. Successful wall processing did not complete the floor deliverable.

## Constraints / Guardrails
R15 establishes a legal sequence from its starting stock, not a mandatory order or a minimum set of prerequisites. It does not establish whether room tracing needs only `wall_network` or also later wall artifacts, whether extrusion or door resolution can be skipped, or whether `floor_slabs` alone satisfies publication.

## Output
A stock-specific route that reuses supplied wall axes, avoids unnecessary wall work, and leaves publication pending until the floor acceptance requirements are established and met.
