# Resolve Door Positions from Source Sheets

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` output by assembling source sheets, calibrating fragments, and processing wall networks.

## Possible Strategies
1. Calibrate east and west fragments using `calibrate_east_sheet` and `calibrate_west_sheet`  
2. Stitch calibrated sheets into an assembled plan via `stitch_sheets`  
3. Extract wall axes across the plan using `extract_wall_axes`  
4. Split axes at intersections with `split_intersections`  
5. Weld coincident endpoints into a network via `weld_endpoints`  
6. Resolve door positions in model coordinates using `resolve_door_positions`  
7. Publish the final output with `publish`

## Retrieved Lessons
- **Calibration Prerequisite**: `resolve_door_positions` requires `assembled_plan`, `east_metric`, and `west_metric` (dependency-fp11-r15)  
- **Axis Dependency**: `resolve_door_positions` must follow `split_intersections` and `weld_endpoints` (dependency-fp11-r15)  
- **Fragment Assembly**: `stitch_sheets` is foundational for coordinate alignment (dependency-fp11-r03)  
- **Resource Constraints**: 12 work units limit parallel processing (dependency-fp11-r19)  

## Execution Checklist
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` on source_sheets  
   - Verify `east_metric` and `west_metric` are in inventory  

2. **Assemble Plan**  
   - Execute `stitch_sheets` with calibrated fragments  
   - Confirm `assembled_plan` is available  

3. **Extract Wall Axes**  
   - Run `extract_wall_axes` on `assembled_plan`  
   - Ensure `wall_axes` is generated  

4. **Split Axes**  
   - Apply `split_intersections` to `wall_axes`  
   - Check for `split_axes` output  

5. **Weld Endpoints**  
   - Use `weld_endpoints` on `split_axes`  
   - Validate `wall_network` creation  

6. **Resolve Door Positions**  
   - Execute `resolve_door_positions` with `wall_network`  
   - Confirm `door_positions` is available  

7. **Publish Output**  
   - Use `publish` when `door_positions` is confirmed in inventory  
   - Ensure no missing prerequisites (e.g., `assembled_plan`)  

## Cautions
- Missing any prerequisite output (e.g., `wall_network`) voids the candidate  
- Resource limits (12 work units) may restrict parallel processing  
- Submission requires all artifacts in inventory  
- Do not skip calibration steps; they are critical for coordinate alignment  
- Verify `door_positions` availability via `inspect` before publishing