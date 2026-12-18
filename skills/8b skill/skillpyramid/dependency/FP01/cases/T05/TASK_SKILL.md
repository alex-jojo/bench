# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with scheduled openings by extruding wall footprints, resolving door positions, and cutting openings in wall solids.

## Possible Strategies
1. **Build Wall Footprints**: Use `split_axes` and `wall_axes` to create wall footprints.
2. **Extrude Walls**: Convert footprints into full-height wall solids.
3. **Resolve Door Positions**: Align openings with model coordinates using wall axes.
4. **Cut Openings**: Execute openings in wall solids using resolved door positions.

## Retrieved Lessons
- **Extrusion Precedence**: `extrude_walls` must occur before `cut_openings` (dependency-fp01-r11).
- **Sequential Workflow**: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (dependency-fp01-r18).
- **Calibration Prerequisites**: `assembled_plan`, `east_metric`, and `west_metric` are foundational inputs (hierarchical-model-completion-workflow).

## Execution Checklist
- **Confirm Inputs**: Ensure `split_axes`, `wall_axes`, and `assembled_plan` are available.  
- **Build Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints`.  
- **Extrude Walls**: Use `extrude_walls` on `wall_footprints` to produce `wall_solids`.  
- **Resolve Door Positions**: Run `resolve_door_positions` with `wall_axes` to obtain `door_positions`.  
- **Cut Openings**: Apply `cut_openings` using `wall_solids` and `door_positions` to create `walls_with_openings`.  
- **Verify Resources**: Confirm remaining work units (≥4) and calls (≥5) before final steps.  
- **Publish**: Use `publish` only when `walls_with_openings` is confirmed in inventory.

## Cautions
- **Order Sensitivity**: Skipping `build_wall_footprints` or `extrude_walls` invalidates subsequent steps.  
- **Resource Limits**: Monitor work units (12 available) and calls (14 remaining).  
- **Input Dependencies**: Ensure `wall_axes` and `split_axes` are present before `build_wall_footprints`.  
- **Submission Condition**: `publish` requires `walls_with_openings` as the sole deliverable.  

Current observations and environment feedback always override this skill.