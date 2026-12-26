---
name: dependency-fp07-r09
description: |
  Floor-Plan Model Completion with Local Pipeline Reuse
---

# Floor-Plan Model Completion (Instance FP07)

## Purpose
Generate a complete floor-plan model (`complete_model`) by ensuring `walls_with_openings` is produced through a validated sequence of operations, leveraging a localized wall-network processing pipeline.

## When to Use
When `assembled_plan` and `wall_axes` are available, and `complete_model` is required for submission. Requires execution of the wall network and room boundary processing pipeline to generate `room_boundaries` as prerequisite context.

## Inputs / Expected Context
- assembled_plan (from stitch_sheets)
- wall_axes (from extract_wall_axes)

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: room_boundaries]
2. Resolve door positions using `resolve_door_positions` → produces `door_positions`
3. Generate wall solids using `extrude_walls` → produces `wall_solids`
4. Cut openings in walls using `cut_openings` (requires `wall_solids` and `door_positions`) → produces `walls_with_openings`

## Verification
Confirm `walls_with_openings` is present in the inventory after execution. Ensure `room_boundaries` is available from the localized pipeline for downstream validation.

## Constraints / Guardrails
- Cannot be reused if `walls_with_openings` has already been generated (single-use processing)
- Requires `assembled_plan` and `wall_axes` as prerequisites
- Depends on successful execution of the wall network pipeline (room_boundaries must be present)

## Output
complete_model (requires `walls_with_openings` in inventory for submission)
