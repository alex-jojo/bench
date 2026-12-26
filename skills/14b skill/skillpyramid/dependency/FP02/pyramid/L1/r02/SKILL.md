---
name: dependency-fp02-r02
description: |
  Provisional Skill: Floor Slab Generation Dependency
---

# Provisional Skill: Floor Slab Generation Dependency

## Purpose
Ensure `floor_slabs` are generated after `room_boundaries` via `build_floor_slabs`, and reuse wall-opening fabrication logic where applicable.

## When to Use
When `room_boundaries` are present but `floor_slabs` are missing, and wall-opening generation is required for deliverables.

## Inputs / Expected Context
- `room_boundaries` (produced by `trace_rooms`)
- `wall_footprints` (produced by `build_wall_footprints`)

## Workflow
1. Execute `trace_rooms` to generate `room_boundaries`.
2. [reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings]
3. Call `build_floor_slabs` to produce `floor_slabs` from `room_boundaries`.

## Verification
Confirm `floor_slabs` and `walls_with_openings` are in the inventory before publication.

## Constraints / Guardrails
- `build_floor_slabs` must be called explicitly after `trace_rooms` (no automatic derivation).
- Reuse of `generate-walls-with-openings` assumes `wall_footprints` are already available.
- This skill does not handle wall network assembly or door-position calibration.

## Output
`floor_slabs` (room floor slabs) and `walls_with_openings` (wall solids with openings).
