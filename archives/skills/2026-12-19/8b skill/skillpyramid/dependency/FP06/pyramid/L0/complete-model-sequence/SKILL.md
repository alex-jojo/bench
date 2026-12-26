---
name: complete-model-sequence
description: |
  Sequential workflow for assembling a complete floor-plan model with walls, openings, rooms, and floor slabs.
---

# Complete Model Assembly Workflow

## Purpose
Execute a validated sequence of operations to construct a fully realized floor-plan model ready for publication.

## When to Use
After all starting_stock artifacts (assembled_plan, metric_mosaic, wall_axes, split_axes) are available and before publication.

## Inputs / Expected Context
- Starting_stock must include: assembled_plan, metric_mosaic, wall_axes, split_axes
- Intermediate outputs required: wall_network, wall_solids, door_positions
- Final artifacts needed: walls_with_openings, room_boundaries, floor_slabs

## Workflow
1. [reuse skill: weld_endpoints | when: wall network required | provides: connected wall structure]
2. [reuse skill: build_wall_footprints | when: footprint generation needed | provides: base wall outlines]
3. [reuse skill: extrude_walls | when: wall solids required | provides: 3D wall structures]
4. [reuse skill: resolve_door_positions | when: door placements determined | provides: precise opening locations]
5. [reuse skill: cut_openings | when: openings needed in walls | provides: walls_with_openings]
6. [reuse skill: trace_rooms | when: room boundaries identified | provides: enclosed space definitions]
7. [reuse skill: build_floor_slabs | when: floor slabs required | provides: finished flooring surfaces]
8. [reuse skill: publish | when: all artifacts confirmed | provides: final model deliverable]

## Verification
Confirm inventory contains: walls_with_openings, room_boundaries, floor_slabs, and all prior outputs. Publication must succeed with no missing artifacts.

## Constraints / Guardrails
- Strict dependency chain: each step requires prior outputs
- Cannot reorder critical steps (e.g., extrude_walls before cut_openings)
- Requires full starting_stock for calibration fragments
- No redundant operations allowed - each step must be executed exactly once

## Output
A complete floor-plan model with walls, door openings, room boundaries, and floor slabs ready for final publication.
