---
name: dependency-fp02-r06
description: |
  Wall Opening Fabrication Workflow with Reused Sequence
---

# Wall Opening Fabrication Workflow

## Purpose
Execute wall-opening fabrication by reusing the standardized extrude-walls-cut-openings-sequence to produce walls_with_openings.

## When to Use
When processing wall axes through a trajectory requiring walls_with_openings, with wall_axes in starting_stock and prior calibration of drawing fragments.

## Inputs / Expected Context
- wall_axes (from extract_wall_axes or similar operations)
- assembled_plan and metric_mosaic (from prior calibration)
- wall_network (generated via split_intersections → weld_endpoints → build_wall_footprints)
- door_positions (from resolve_door_positions or similar operations)

## Workflow
1. [reuse skill: split-intersections | when: wall_axes available | provides: split_axes]
2. [reuse skill: weld-endpoints | when: split_axes available | provides: wall_network]
3. [reuse skill: build-wall-footprints | when: wall_network available | provides: wall_footprints]
4. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]

## Verification
Confirm walls_with_openings is in inventory after executing the full workflow sequence.

## Constraints / Guardrails
- Requires prior calibration of drawing fragments (assembled_plan and metric_mosaic)
- Cannot reuse wall_solids from prior processing (single-use constraint)
- Must maintain execution order: split_intersections → weld_endpoints → build_wall_footprints before invoking the shared sequence
- Requires sufficient work units to complete all operations

## Output
walls_with_openings (wall solids with scheduled openings cut)
