---
name: dependency-fp03-r09
description: |
  Construct Room Floors and Wall Openings in Sequence with Reuse
---

# Construct Room Floors and Wall Openings in Sequence with Reuse

## Purpose
Provide a workflow for constructing room floors and wall openings, reusing a shared atomic capability for floor slab generation and room boundary tracing.

## When to Use
When starting with wall_footprints, split_axes, and assembled_plan, and needing to generate floor_slabs and walls_with_openings for model completion.

## Inputs / Expected Context
- Wall footprints (wall_footprints)
- Split wall axes (split_axes)
- Assembled plan (assembled_plan)
- Starting_stock containing west_metric/east_metric calibration data

## Workflow
1. Extrude walls to generate wall_solids (extrude_walls)
2. [reuse skill: calibrate-stitch-process-axes-trace-build | when: trace_rooms and build_floor_slabs needed | provides: floor_slabs and room_boundaries]
3. Resolve door positions in model coordinates (resolve_door_positions)
4. Cut openings in wall_solids (cut_openings)
5. Publish when floor_slabs and walls_with_openings are confirmed in inventory

## Verification
Confirm presence of both floor_slabs and walls_with_openings in inventory after execution

## Constraints / Guardrails
- Requires wall_solids from extrude_walls before resolving door positions
- Cannot be used if wall_network or room_boundaries are already required in workflow
- Assumes assembled_plan is available in starting_stock (no calibration steps needed)

## Output
- floor_slabs (room floor geometry)
- walls_with_openings (wall solids with cut openings)
