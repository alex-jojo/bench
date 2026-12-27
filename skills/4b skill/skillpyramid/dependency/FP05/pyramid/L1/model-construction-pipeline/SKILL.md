---
name: model-construction-pipeline
description: |
  A high-level workflow for constructing architectural models through sequential calibration, assembly, and detailed processing.
---

# Model Construction Pipeline

## Purpose
A structured approach to architectural model development, combining calibration, assembly, and spatial processing into a cohesive workflow.

## When to Use
Tasks requiring sequential calibration of fragments, assembly of plans, and detailed wall/room processing to generate final architectural models.

## Inputs / Expected Context
- Calibrated fragments (east_metric, west_metric)
- Starting plan fragments (source_sheets)
- Pre-existing wall axes and intersections
- Required deliverables (floor_slabs, walls_with_openings, complete_model)

## Workflow
1. **Calibrate Fragments**: Use calibrate_east_sheet and calibrate_west_sheet to establish metric standards.
2. **Assemble Plan**: Stitch fragments into an assembled_plan using stitch_sheets.
3. **Extract Axes**: Identify wall axes with extract_wall_axes.
4. **Split Intersections**: Process axes at crossings with split_intersections.
5. **Weld Endpoints**: Join wall endpoints into a coherent network with weld_endpoints.
6. **Resolve Openings**: Locate door positions with resolve_door_positions.
7. **Build Elements**: 
   - Extrude walls to create wall_solids
   - Cut openings in walls to produce walls_with_openings
   - Trace rooms to define boundaries
   - Build floor slabs using room boundaries
8. **Publish**: Confirm all required artifacts (metric_mosaic, door_positions, walls_with_openings) are present before final submission.

## Verification
- All required outputs (floor_slabs, walls_with_openings, complete_model) must be confirmed in the inventory.
- Final publish action is only valid when all artifacts meet acceptance criteria.

## Constraints / Guardrails
- Steps must follow strict sequential order (calibrate → assemble → process → build → publish).
- No repeated processing of completed steps.
- Missing critical operations (e.g., cut_openings) void the candidate.
- Single-use processing rules apply to all tools.

## Output
A complete architectural model validated through sequential calibration, assembly, and spatial processing steps.
