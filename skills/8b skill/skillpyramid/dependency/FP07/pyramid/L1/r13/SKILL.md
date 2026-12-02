---
name: dependency-fp07-r13
description: |
  Ensure trace_rooms precedes build_floor_slabs by reusing wall network preparation sequence.
---

# Dependency-FP07-R13: Floor Slab Preparation Sequence

## Purpose
Guarantee that `trace_rooms` is executed before `build_floor_slabs` to generate required room boundaries for floor slab creation.

## When to Use
When `build_floor_slabs` depends on room boundaries derived from wall networks, and `room_boundaries` is not pre-existing in starting stock.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- `split_axes` (from splitting intersections)
- `wall_network` (from welding endpoints)

## Workflow
1. [reuse skill: wall-network-preparation | when: wall axes and network exist | provides: room_boundaries]
2. Execute `build_floor_slabs` using the produced `room_boundaries` to create floor slabs.

## Verification
Confirm `room_boundaries` from wall-network-preparation and successful `build_floor_slabs` output in inventory.

## Constraints / Guardrails
- Requires full wall network preparation sequence as prerequisite.
- Cannot bypass wall-network-preparation if `room_boundaries` is not pre-existing.
- Maintains original sequence dependency while reusing shared operations.

## Output
- `floor_slabs` (final deliverable)
- `room_boundaries` (intermediate output from reused skill)
