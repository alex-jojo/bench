# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve `door_positions` by assembling drawing fragments, calibrating, extracting wall axes, forming a wall network, and explicitly invoking the `resolve_door_positions` tool with required inputs.

## Possible Strategies
1. Assemble source sheets into a coherent plan
2. Calibrate the plan for metric alignment
3. Extract and split wall axes
4. Weld wall endpoints into network
5. Resolve door positions using the integrated wall network

## Retrieved Lessons
- **dependency-fp10-r07**: Requires explicit tool invocation for door resolution after wall processing
- **extrude-and-cut**: Establishes dependency chain for wall solids and openings
- **dependency-fp10-r01**: Integrates wall network data for geometric consistency

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` to assemble `source_sheets` into `assembled_plan`  
2. **Calibrate Mosaic**: Apply `calibrate_mosaic` to `assembled_plan` for metric alignment  
3. **Extract Wall Axes**: Execute `extract_wall_axes` to define wall structural lines  
4. **Split Axes**: Run `split_intersections` to divide axes at junctions  
5. **Weld Endpoints**: Join coincident endpoints with `weld_endpoints` to form wall network  
6. **Resolve Door Positions**: Explicitly invoke `resolve_door_positions` with:  
   - `assembled_plan` (from stitching)  
   - `metric_mosaic` (from calibration)  
   - `wall_axes` (from extraction)  
7. **Verify Output**: Confirm `door_positions` appears in `available_outputs`  
8. **Publish**: Use `publish` once all artifacts are validated  

## Cautions
- **Mandatory Order**: Wall processing steps must precede door resolution  
- **Dependency Chain**: `resolve_door_positions` requires `assembled_plan`, `metric_mosaic`, and `wall_axes`  
- **No Redundancy**: Excludes non-essential steps like `build_wall_footprints` unless explicitly needed  
- **Tool Enforcement**: `resolve_door_positions` must be called explicitly; no implicit derivation allowed  

Current observations and environment feedback always override this skill.