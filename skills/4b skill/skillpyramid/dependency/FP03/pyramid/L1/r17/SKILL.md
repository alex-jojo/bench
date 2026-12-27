---
name: dependency-fp03-r17
description: |
  Provisional Skill: Ensure critical processing steps are executed to generate required outputs.
---

# Provisional Skill: Ensure Critical Processing Steps

## Purpose
Guarantee execution of essential processing steps to generate required outputs like `walls_with_openings`.

## When to Use
When critical outputs like `walls_with_openings` are missing and the required processing steps (e.g., `cut_openings`) are not executed.

## Inputs / Expected Context
- wall_axes: Extracted wall axes from the plan
- split_axes: Split intersection axes for precise alignment
- wall_solids: Wall structures for opening placement
- east_metric: Calibrated east fragment
- west_metric: Calibrated west fragment
- assembled_plan: Stitched drawing fragments

## Workflow
1. Verify wall_axes and split_axes are available in the inventory
2. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
3. Confirm door_positions is generated and confirmed in the inventory
4. Execute cut_openings to generate walls_with_openings
5. Validate walls_with_openings is present in the inventory before submission

## Verification
Check that walls_with_openings is produced and confirmed in the inventory after execution of cut_openings.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available before resolve-door-positions
- cut_openings must be executed after door_positions is generated
- Single-use tools cannot be repeated with missing inputs
- Cannot proceed without valid wall_solids context

## Output
walls_with_openings: Wall structures with scheduled door openings
