---
name: dependency-fp03-r19
description: |
  Provisional Skill for Floor-Plan Model Completion with Reused Room Tracing
---

# Provisional Skill for Floor-Plan Model Completion with Reused Room Tracing

## Purpose
Deliver the `complete_model` (room floors and walls with door openings) by coordinating wall extrusion, door positioning, and floor slab construction with reused room boundary tracing.

## When to Use
When building a floor-plan model that requires `walls_with_openings` and `floor_slabs` as prerequisites for publishing, and when a `wall_network` is available for room boundary extraction.

## Inputs / Expected Context
- Confirmed `wall_network` from prior wall processing (e.g., `weld_endpoints`).
- Completed `wall_footprints` as a prerequisite for wall extrusion.

## Workflow
1. After `wall_footprints`, run `extrude_walls` → `resolve_door_positions` → `cut_openings` to generate `walls_with_openings`.
2. [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries].
3. Concurrently, run `build_floor_slabs` using `room_boundaries` as input.
4. Confirm presence of `walls_with_openings` and `floor_slabs` before executing `publish`.

## Verification
- Confirm `walls_with_openings` and `floor_slabs` are present in the inventory.
- Ensure `room_boundaries` is generated via the reuse reference.

## Constraints / Guardrails
- Repeating [reuse skill: trace-rooms-for-room-boundaries] on the same `wall_network` voids the candidate.
- Requires a valid `wall_network` input; invalid geometry may produce incomplete or incorrect boundaries.
- Publishing before `walls_with_openings` and `floor_slabs` is invalid.

## Output
`complete_model` deliverable containing `walls_with_openings` and `floor_slabs`.
