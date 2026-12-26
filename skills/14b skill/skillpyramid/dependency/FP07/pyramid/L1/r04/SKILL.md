---
name: dependency-fp07-r04
description: |
  Wall Model Construction with Reused Pipeline Dependency
---

# Wall Model Construction with Reused Pipeline Dependency

## Purpose
Construct wall models with openings by reusing a standardized pipeline for wall network and room boundary generation, then applying task-specific operations for wall extrusion and opening cuts.

## When to Use
When wall_axes and assembled_plan are available, and walls_with_openings is required as output. This skill assumes the wall-network-and-room-boundary-processing-pipeline has already been executed.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: wall_footprints and room_boundaries]
2. Extrude walls from wall_footprints using `extrude_walls` → produces wall_solids
3. Resolve door positions using `resolve_door_positions` → produces door_positions
4. Cut openings in wall_solids using door_positions via `cut_openings` → produces walls_with_openings

## Verification
Confirm walls_with_openings is present in inventory. Verify wall_solids was generated from extrude_walls and door_positions was used in cut_openings. Confirm pipeline outputs (split_axes, wall_network, wall_footprints, room_boundaries) are available in inventory.

## Constraints / Guardrails
- Requires explicit execution of extrude_walls before cut_openings
- Cannot reuse wall_footprints directly without extruding to wall_solids
- Depends on pipeline completion before proceeding to wall extrusion

## Output
walls_with_openings (with intermediate outputs: wall_solids, door_positions)
