---
name: dependency-fp07-r01
description: |
  Floor Slab Construction Workflow with Reused Wall Processing Pipeline
---

# Floor Slab Construction Workflow

## Purpose
Construct floor slabs by assembling drawing fragments and reusing a standardized wall network/room boundary processing pipeline.

## When to Use
When building floor slabs from fragmented drawings that require wall-axis processing to generate room boundaries as input.

## Inputs / Expected Context
- east_metric (from calibrate_east_sheet)
- west_metric (from calibrate_west_sheet)
- source_sheets (original drawing fragments)
- assembled_plan (from stitch_sheets)
- wall_axes (from extract_wall_axes)

## Workflow
1. Stitch drawing fragments using `stitch_sheets` → produces assembled_plan
2. Extract wall axes across the plan using `extract_wall_axes` → produces wall_axes
3. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes + assembled_plan available | provides: room_boundaries + intermediates]
4. Build floor slabs using `build_floor_slabs` → produces floor_slabs

## Verification
Confirm presence of:
- floor_slabs in inventory
- room_boundaries (from pipeline)
- wall_footprints (from pipeline)
- split_axes (from pipeline)
- wall_network (from pipeline)

## Constraints / Guardrails
- Requires assembled_plan before pipeline execution
- Cannot reuse pipeline if any step in the pipeline has already been completed
- Depends on wall_axes from extract_wall_axes (not included in pipeline)

## Output
floor_slabs (with room_boundaries, wall_footprints, split_axes, wall_network available in inventory)
