# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `walls_with_openings` by executing a validated wall preparation sequence that includes footprints, extrusion, door positioning, and cutting.

## Possible Strategies
1. Reuse the `wall-preparation-sequence` to generate `walls_with_openings`, `wall_network`, `wall_solids`, and `door_positions`.
2. Ensure prerequisites like `assembled_plan` and `metric_mosaic` are available before initiating the sequence.

## Retrieved Lessons
- **dependency-fp06-r04**: Standardized wall preparation sequence includes `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings`.
- **dependency-fp06-r05**: `cut_openings` requires `wall_solids` and `door_positions` as inputs.
- **dependency-fp06-r08**: Validated workflow replaces manual steps with a reusable sequence for efficiency.

## Execution Checklist
- **Check Inventory**: Confirm `assembled_plan` and `source_sheets` are available (starting_stock).  
- **Build Wall Footprints**: Use `build_wall_footprints` if `wall_footprints` is missing.  
- **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids` from `wall_footprints`.  
- **Resolve Door Positions**: Run `resolve_door_positions` to determine opening coordinates.  
- **Cut Openings**: Apply `cut_openings` to `wall_solids` using `door_positions`.  
- **Verify Output**: Confirm `walls_with_openings` is in the inventory.  
- **Publish**: Use `publish` to finalize the deliverable once all requirements are met.

## Cautions
- **Prerequisites**: Missing `assembled_plan` or `metric_mosaic` will block the sequence.  
- **Single-Use Rules**: Cannot repeat steps after completion; ensure all operations are executed once.  
- **Dependency Chain**: `cut_openings` depends on both `wall_solids` and `door_positions`; incomplete inputs will fail.  
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding the 14 calls and 12 work units.  

Current observations and environment feedback always override this skill.