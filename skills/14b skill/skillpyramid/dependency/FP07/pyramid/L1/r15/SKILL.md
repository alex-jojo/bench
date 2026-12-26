---
name: dependency-fp07-r15
description: |
  Floor Slab Construction with Shared Pipeline Dependency
---

# Floor Slab Construction with Shared Pipeline Dependency

## Purpose
Generate room floor slabs (`floor_slabs`) by reusing a standardized wall-network and room-boundary processing pipeline as a prerequisite.

## When to Use
When `wall_solids` are available from `extrude_walls` and room boundaries (`room_boundaries`) are needed as input for floor slab generation.

## Inputs / Expected Context
- `wall_solids` (from `extrude_walls`)
- `wall_axes` (from `extract_wall_axes`)
- `assembled_plan` (from `stitch_sheets`)

## Workflow
1. Ensure `extrude_walls` has completed, producing `wall_solids`.
2. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: room_boundaries]
3. Call `build_floor_slabs` using `wall_solids` and `room_boundaries` as inputs.

## Verification
Confirm `floor_slabs` is present in the inventory. Verify the shared pipeline's intermediate outputs (`split_axes`, `wall_network`, `wall_footprints`) are explicitly tracked for downstream reuse.

## Constraints / Guardrails
- Cannot be reused if any step in the pipeline or `build_floor_slabs` has already been completed (single-use processing)
- Requires `wall_solids` from `extrude_walls` and `room_boundaries` from the shared pipeline as prerequisites
- Does not include calibration, stitching, or door positioning logic

## Output
`floor_slabs` (with `room_boundaries` and `wall_solids` as implicit prerequisites)
