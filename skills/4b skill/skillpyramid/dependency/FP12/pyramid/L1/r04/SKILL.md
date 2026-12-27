---
name: dependency-fp12-r04
description: |
  Sequence of Processing for Floor-Plan Completion
---

# Sequence of Processing for Floor-Plan Completion

## Purpose
Execute critical steps to generate the complete model deliverable, delegating door position resolution to a specialized tool.

## When to Use
When wall footprints, wall solids, and room boundaries are available for door placement.

## Inputs / Expected Context
- wall_footprints (from build_wall_footprints)
- wall_solids (from extrude_walls)
- room_boundaries (from trace_rooms)
- wall_network (from weld_endpoints)
- split_axes (from split_intersections)
- wall_axes (from extract_wall_axes)

## Workflow
1. [reuse skill: build_wall_footprints | when: wall_footprints available | provides: wall_footprints]
2. [reuse skill: extrude_walls | when: wall_solids needed | provides: wall_solids]
3. [reuse skill: resolve-door-positions | when: wall_network and room_boundaries available | provides: door_positions]
4. [reuse skill: cut_openings | when: walls_with_openings required | provides: walls_with_openings]

## Verification
Confirm that door_positions is in the confirmed inventory and that walls_with_openings is generated.

## Constraints / Guardrails
- Requires wall_network and room_boundaries to be completed before resolving door positions.
- Ensures calibration and stitching steps are performed if validation fails.

## Output
complete_model (accepted via publish) when all required outputs are confirmed.
