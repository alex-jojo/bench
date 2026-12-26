---
name: dependency-fp02-r01
description: |
  Provisional Skill: Door Position Workflow with Wall-Opening Fabrication
---

# Door Position Workflow with Wall-Opening Fabrication

## Purpose
Deliver `door_positions` for a floor plan and optionally produce `walls_with_openings` by processing `assembled_plan` through a calibrated wall-axis workflow, delegating the extrusion and cutting sequence to a shared atomic operation.

## When to Use
When processing an `assembled_plan` to derive door positions and optionally fabricate walls with openings, ensuring metric consistency and connected wall networks.

## Inputs / Expected Context
- assembled_plan (from stitch_sheets or similar operations)
- calibrate_mosaic must be executed first to ensure metric alignment
- wall_network and door_positions are prerequisites for optional wall-opening fabrication

## Workflow
1. [reuse skill: calibrate-mosaic | when: assembled_plan available | provides: metric_mosaic]
2. [reuse skill: extract-wall-axes | when: metric_mosaic available | provides: wall_axes]
3. [reuse skill: split-intersections | when: wall_axes available | provides: split_axes]
4. [reuse skill: weld-endpoints | when: split_axes available | provides: wall_network]
5. [reuse skill: resolve-door-positions | when: wall_network available | provides: door_positions]
6. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]

## Verification
Confirm `door_positions` is in inventory after step 5. If `walls_with_openings` is required, verify it exists after step 6.

## Constraints / Guardrails
- `calibrate_mosaic` must precede all wall-axis operations
- `split_intersections` is optional if wall axes are non-intersecting
- `extrude-walls-cut-openings-sequence` requires wall_network and door_positions as explicit inputs
- Cannot reuse wall_solids from prior processing (single-use constraint)

## Output
door_positions (model coordinates of scheduled openings), optionally walls_with_openings (wall solids with scheduled openings cut)
