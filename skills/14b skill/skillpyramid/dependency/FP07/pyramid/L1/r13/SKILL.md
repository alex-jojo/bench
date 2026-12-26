---
name: dependency-fp07-r13
description: |
  Provisional Skill: Floor Slab Generation Workflow (with shared pipeline reuse)
---

# Floor Slab Generation Workflow

## Purpose
Generate floor slabs for enclosed rooms by reusing a standardized wall network and room boundary processing pipeline, then producing floor slabs from room boundaries.

## When to Use
When starting stock includes `assembled_plan` and `wall_axes` (as in trajectory R13), and `floor_slabs` are required for publication. Assumes prior calibration (`east_metric`, `west_metric`) and assembly (`assembled_plan`) are complete.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_axes` (from extract_wall_axes)
- `east_metric` and `west_metric` (from calibration, assumed complete)

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: room_boundaries and intermediates]
2. Use `room_boundaries` to execute `build_floor_slabs` → produces `floor_slabs`
3. Confirm `floor_slabs` in inventory and execute `publish`

## Verification
- Confirm `floor_slabs` is present in inventory before publication
- Ensure pipeline intermediates (`split_axes`, `wall_network`, `wall_footprints`, `room_boundaries`) are tracked for downstream reuse

## Constraints / Guardrails
- Cannot be reused if any pipeline step has already been completed (single-use processing)
- Requires `assembled_plan` and `wall_axes` as prerequisites
- Assumes prior calibration (`east_metric`, `west_metric`) and assembly (`assembled_plan`) are complete
- Does not include calibration, stitching, or door positioning logic

## Output
`floor_slabs` (and intermediate artifacts from pipeline: `split_axes`, `wall_network`, `wall_footprints`, `room_boundaries`)
