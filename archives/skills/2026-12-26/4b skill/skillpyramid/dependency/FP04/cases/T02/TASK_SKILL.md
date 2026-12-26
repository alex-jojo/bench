# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using existing wall axes, split axes, and calibrated plan data to generate the required `door_positions` output.

## Possible Strategies
1. **Input Validation**: Confirm availability of `wall_axes` and `split_axes` from starting stock.  
2. **Coordinate Alignment**: Use `calibrate_mosaic` (if not already calibrated) to ensure plan consistency.  
3. **Door Resolution**: Apply `resolve_door_positions` to map openings to model coordinates.  
4. **Output Verification**: Check if `door_positions` is confirmed in `available_outputs` before publishing.

## Retrieved Lessons
- **`resolve_door_positions`**: Requires `wall_axes` and `split_axes` for axis-based positioning.  
- **`calibrate_mosaic`**: Ensures coordinate alignment between fragments (use if `metric_mosaic` is not already calibrated).  
- **`stitch_sheets`**: Integrates fragments into a unified plan (use if `assembled_plan` is not already present).  

## Execution Checklist
1. **Confirm Inputs**:  
   - Check that `wall_axes` and `split_axes` are in `available_outputs` (confirmed in starting stock).  
   - Verify `metric_mosaic` is calibrated (if not, use `calibrate_mosaic` first).  

2. **Execute Tool**:  
   - Run `resolve_door_positions` to generate `door_positions`.  
   - Ensure no prior use of this tool (single-use constraint).  

3. **Validate Output**:  
   - Confirm `door_positions` is in `available_outputs`.  
   - Ensure all required artifacts (e.g., `wall_axes`, `split_axes`) are present.  

4. **Publish**:  
   - Use `publish` only when `door_positions` is confirmed and all resources are allocated.  

## Cautions
- **Input Dependency**: Skip `resolve_door_positions` if `wall_axes` or `split_axes` are missing.  
- **Single-Use Rule**: Do not re-run `resolve_door_positions` after it has been applied.  
- **Resource Management**: Monitor work units (12 available) to avoid exceeding limits.  
- **Coordinate Consistency**: If `metric_mosaic` is uncalibrated, calibrate it first using `calibrate_mosaic`.  

Current observations and environment feedback always override this skill.