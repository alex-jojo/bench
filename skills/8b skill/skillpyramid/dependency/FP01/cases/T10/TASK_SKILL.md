# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by sequentially processing wall data, calibrating fragments, and preparing openings.

## Possible Strategies
1. Assemble fragmented drawings into a coherent plan using `stitch_sheets` and calibrate fragments with `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic`.
2. Extract and refine wall axes via `extract_wall_axes`, split them at intersections with `split_intersections`, and weld endpoints into a network using `weld_endpoints`.
3. Generate full-height walls with `extrude_walls` and cut openings with `cut_openings` to produce `walls_with_openings`.
4. Resolve door positions using `resolve_door_positions` with the prepared wall data.
5. Submit the final output via `publish`.

## Retrieved Lessons
- **Wall Openings Dependency** (`dependency-fp01-r07`): `resolve_door_positions` requires `walls_with_openings`, which depends on `cut_openings` after `extrude_walls`.
- **Axis Preparation** (`dependency-fp01-r16`): Splitting wall axes (`split_intersections`) and welding endpoints (`weld_endpoints`) are prerequisites for accurate door positioning.
- **Sequential Processing** (`dependency-fp01-r14`): Wall extrusion (`extrude_walls`) and opening cuts (`cut_openings`) must precede door resolution to ensure structural alignment.

## Execution Checklist
1. **Assemble Plan**: Use `stitch_sheets` to register source_sheets into `assembled_plan`.  
   - *Check*: Confirm `assembled_plan` is in available_outputs.  

2. **Calibrate Fragments**: Execute `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic` to align fragments.  
   - *Check*: Verify `east_metric`, `west_metric`, and `metric_mosaic` are present.  

3. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.  
   - *Check*: Ensure `wall_axes` is available.  

4. **Split and Weld Axes**: Use `split_intersections` to create `split_axes`, then `weld_endpoints` to form `wall_network`.  
   - *Check*: Confirm `split_axes` and `wall_network` are in inventory.  

5. **Extrude Walls**: Apply `extrude_walls` to produce `wall_solids`.  
   - *Check*: Validate `wall_solids` exists.  

6. **Cut Openings**: Execute `cut_openings` to generate `walls_with_openings`.  
   - *Check*: Ensure `walls_with_openings` is available.  

7. **Resolve Door Positions**: Use `resolve_door_positions` to calculate `door_positions`.  
   - *Check*: Confirm `door_positions` is in available_outputs.  

8. **Submit Output**: Call `publish` to deliver `door_positions` as the final deliverable.  
   - *Check*: Ensure all required outputs are present before submission.  

## Cautions
- **Starting Stock Assumption**: This workflow assumes `source_sheets` are available in starting_stock. If missing, adjust steps to account for absent inputs.
- **Sequential Dependency**: Skipping any step (e.g., omitting `split_intersections`) will fail `resolve_door_positions`. Process steps in strict order.
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding limits during sequential operations.
- **Calibration Requirement**: Calibration steps (`calibrate_east_sheet`, etc.) are critical for aligning fragments; omitting them will invalidate wall data.  

Current observations and environment feedback always override this skill.