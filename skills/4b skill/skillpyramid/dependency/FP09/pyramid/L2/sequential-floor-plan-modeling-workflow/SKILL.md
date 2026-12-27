---
name: sequential-floor-plan-modeling-workflow
description: |
  A standardized procedural schema for floor-plan modeling that integrates calibration, assembly, structural setup, and final publication.
---

# Sequential Floor-Plan Modeling Workflow

## Purpose
A high-level framework for creating floor plans through sequential tool use, calibration, and final assembly.

## When to Use
For tasks requiring floor-plan modeling with calibration, stitching, wall network construction, door positioning, and final model publication.

## Inputs / Expected Context
- Starting stock outputs (e.g., `assembled_plan`, `east_metric`, `west_metric`)
- Required calibration of fragments (east/west sheets)
- Wall axes and intersection data
- Room boundaries and wall network

## Workflow
1. **Calibrate Fragments**: Align east/west sheets using fragment-specific calibration tools (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`).  
2. **Stitch Plan**: Combine fragments into an assembled plan via `stitch_sheets`.  
3. **Extract Axes**: Identify wall axes with `extract_wall_axes`.  
4. **Split Intersections**: Process axes at junctions with `split_intersections`.  
5. **Weld Endpoints**: Unify wall endpoints into a network via `weld_endpoints`.  
6. **Trace Rooms**: Define room boundaries with `trace_rooms`.  
7. **Build Structures**: Generate floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`).  
8. **Extrude Walls**: Create full-height walls via `extrude_walls`.  
9. **Resolve Doors**: Locate openings with `resolve_door_positions`.  
10. **Cut Openings**: Modify walls with `cut_openings` to include door placements.  
11. **Publish Model**: Finalize with `publish` after all artifacts are confirmed.

## Verification
- All required outputs (`floor_slabs`, `walls_with_openings`, `complete_model`) are present in `available_outputs`.  
- `publish` is called only after all dependencies are met.  
- Process score reaches 1.0 with no candidate voiding.

## Constraints / Guardrails
- Sequential processing required; no repeated operations.  
- Single-use tools; reuse confirmed outputs only.  
- Calibration steps must align fragments before stitching.  
- Door positioning depends on validated wall networks.

## Output
A complete floor-plan model (`complete_model`) with calibrated fragments, structured walls, and resolved door openings.
