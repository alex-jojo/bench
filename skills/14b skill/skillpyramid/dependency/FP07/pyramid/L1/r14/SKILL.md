---
name: dependency-fp07-r14
description: |
  Wall Opening Preparation Workflow with Shared Pipeline Reuse
---

# Wall Opening Preparation Workflow

## Purpose
Generate wall openings (walls_with_openings) by reusing standardized wall network and room boundary processing, then applying door position resolution and cutting operations.

## When to Use
When wall_solids are already present in inventory and walls_with_openings are required, leveraging the shared wall-network-and-room-boundary-processing-pipeline for foundational geometry.

## Inputs / Expected Context
- wall_solids (from starting_stock or prior processing)
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: room_boundaries and intermediate artifacts]
2. Resolve door positions in model coordinates using `resolve_door_positions` → produces door_positions
3. Cut openings in wall_solids using resolved positions via `cut_openings` → produces walls_with_openings

## Verification
Confirm presence of walls_with_openings in inventory. Verify pipeline intermediates (split_axes, wall_network, room_boundaries) are available for downstream reuse.

## Constraints / Guardrails
- Requires pre-existing wall_solids (no extrusion step needed)
- Pipeline reuse must occur before door positioning
- Does not handle wall axis generation or plan stitching

## Output
walls_with_openings (with room_boundaries, split_axes, wall_network, wall_footprints available for reuse)
