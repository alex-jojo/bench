# Cut Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural-model-processing: Generate walls_with_openings by sequentially assembling source sheets, calibrating fragments, extracting wall axes, extruding walls, and cutting scheduled openings.

## Possible Strategies
- **Calibrate Fragments**: Use `calibrate_east_sheet` to produce `east_metric` (since `west_metric` is already in starting_stock).
- **Assemble Plan**: Use `stitch_sheets` to create `assembled_plan` from `source_sheets`.
- **Extract Axes**: Use `extract_wall_axes` to get `wall_axes`.
- **Split Intersections**: Use `split_intersections` to produce `split_axes`.
- **Weld Endpoints**: Use `weld_endpoints` to create `wall_network`.
- **Build Wall Footprints**: Use `build_wall_footprints` to generate `wall_footprints`.
- **Extrude Walls**: Use `extrude_walls` to create `wall_solids`.
- **Resolve Door Positions**: Use `resolve_door_positions` to get `door_positions`.
- **Cut Openings**: Use `cut_openings` to produce `walls_with_openings`.

## Retrieved Lessons
- **Model Construction Pipeline**: Requires sequential calibration, assembly, and spatial processing to generate final models.
- **Dependency-fp05-r14**: Validated sequence of `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` for `walls_with_openings`.
- **Dependency-fp05-r09**: Confirmed that `extrude_walls` and `cut_openings` are critical for final output, with no need for calibration tools if starting_stock includes calibrated fragments.

## Execution Checklist
1. **Calibrate East Sheet**: `calibrate_east_sheet` (produces `east_metric`)  
2. **Stitch Sheets**: `stitch_sheets` (produces `assembled_plan`)  
3. **Extract Wall Axes**: `extract_wall_axes` (produces `wall_axes`)  
4. **Split Intersections**: `split_intersections` (produces `split_axes`)  
5. **Weld Endpoints**: `weld_endpoints` (produces `wall_network`)  
6. **Build Wall Footprints**: `build_wall_footprints` (produces `wall_footprints`)  
7. **Extrude Walls**: `extrude_walls` (produces `wall_solids`)  
8. **Resolve Door Positions**: `resolve_door_positions` (produces `door_positions`)  
9. **Cut Openings**: `cut_openings` (produces `walls_with_openings`)  

**Verify**: Ensure `wall_solids` and `door_positions` are confirmed in the inventory before executing `cut_openings`.

## Cautions
- **Redundant Calibrations**: Avoid re-running `calibrate_east_sheet` or `calibrate_west_sheet` if outputs are already in starting_stock.  
- **Missing Inputs**: If `wall_solids` or `door_positions` are missing, the final `cut_openings` step will fail.  
- **Single-Use Processing**: Repeating completed steps (e.g., `stitch_sheets`) voids the candidate.  
- **Starting Stock**: Reuse `source_sheets` and `west_metric` where applicable, but ensure all required outputs are confirmed in the inventory before publication.  

Current observations and environment feedback always override this skill.