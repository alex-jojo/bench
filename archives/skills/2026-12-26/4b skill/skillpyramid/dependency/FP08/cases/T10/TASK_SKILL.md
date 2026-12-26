# Door-Position Calibration Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Calibrate east/west drawing fragments, extract wall axes, and resolve door positions in model coordinates to fulfill the "Door-position table" deliverable.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare east/west fragments for alignment.  
2. **Stitch Sheets**: Apply `stitch_sheets` to register fragments into a common frame (`assembled_plan`).  
3. **Extract Wall Axes**: Use `extract_wall_axes` to define wall boundaries across the plan.  
4. **Split Intersections**: Execute `split_intersections` to refine axis intersections.  
5. **Weld Endpoints**: Run `weld_endpoints` to create a continuous wall network (`wall_network`).  
6. **Resolve Door Positions**: Apply `resolve_door_positions` to locate scheduled openings in model coordinates.  
7. **Publish**: Use `publish` when `door_positions` is confirmed in `available_outputs`.

## Retrieved Lessons
- **`resolve_door_positions`**: Directly produces `door_positions` when `wall_solids` and `wall_network` are available.  
- **`stitch_sheets`**: Aligns fragments into a unified plan (`assembled_plan`).  
- **`extract_wall_axes`**: Provides structural data for wall networks.  
- **`calibrate_east_sheet`/`calibrate_west_sheet`**: Prepares fragments for stitching and axis extraction.  

## Execution Checklist
1. **Calibrate East/West Sheets**:  
   - `calibrate_east_sheet` (produces `east_metric`)  
   - `calibrate_west_sheet` (produces `west_metric`)  
2. **Stitch Fragments**:  
   - `stitch_sheets` (produces `assembled_plan`)  
3. **Extract Wall Axes**:  
   - `extract_wall_axes` (produces `wall_axes`)  
4. **Split Intersections**:  
   - `split_intersections` (produces `split_axes`)  
5. **Weld Endpoints**:  
   - `weld_endpoints` (produces `wall_network`)  
6. **Resolve Door Positions**:  
   - `resolve_door_positions` (produces `door_positions`)  
7. **Publish**:  
   - `publish` (requires `door_positions` in `available_outputs`)  

## Cautions
- **Prerequisite Checks**: Ensure `wall_axes`, `assembled_plan`, and `wall_network` are available before resolving door positions.  
- **Single-Use Processing**: Repeating steps voids the candidate; only missing operations are executed.  
- **Resource Constraints**: Limited `work_units` and `release_candidates` may restrict intermediate steps.  
- **Failure Handling**: If `resolve_door_positions` fails, the work order ends immediately.  

Current observations and environment feedback always override this skill.