---
name: dependency-fp07-r02
description: |
  Build Floor Slabs After Wall Openings Are Cut (with shared pipeline reuse)
---

# Build Floor Slabs After Wall Openings Are Cut

## Purpose
Generate floor slabs for the complete model by leveraging a standardized wall-network-and-room-boundary-processing-pipeline to ensure room boundaries are processed before slab generation.

## When to Use
When `walls_with_openings` is available and `floor_slabs` is required for the `complete_model` deliverable, but room boundaries have not yet been processed through the shared pipeline.

## Inputs / Expected Context
- walls_with_openings (from cut_openings)
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes + assembled_plan available | provides: room_boundaries]
2. Execute `build_floor_slabs` using the processed room boundaries as contextual input

## Verification
Confirm `floor_slabs` is present in the inventory and `publish` succeeds when combined with `walls_with_openings`.

## Constraints / Guardrails
- Assumes wall-network-and-room-boundary-processing-pipeline has not been executed elsewhere in the workflow
- Requires wall_axes and assembled_plan as prerequisites for the reused pipeline
- Does not include calibration, stitching, or door positioning logic

## Output
floor_slabs (required for complete_model deliverable)
