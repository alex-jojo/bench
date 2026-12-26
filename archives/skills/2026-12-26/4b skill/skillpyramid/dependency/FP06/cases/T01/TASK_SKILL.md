# Floor-Plan Model Construction Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with scheduled door openings through sequential, irreversible processing steps.

## Possible Strategies
1. Calibrate east/west fragments first to establish metric alignment.
2. Stitch fragments to create an assembled plan.
3. Extract wall axes and split intersections to define wall network geometry.
4. Weld endpoints to form coherent wall structures.
5. Extrude walls to generate full-height solids.
6. Resolve door positions and cut openings to incorporate scheduled door openings.
7. Trace room boundaries and build floor slabs.
8. Final calibration and publication.

## Retrieved Lessons
- **Calibration-first workflow**: Start with east/west sheet calibration (calibrate_east_sheet, calibrate_west_sheet) to ensure metric consistency.
- **Sequential dependency**: Wall network foundation (weld_endpoints → split_intersections → wall_network) must precede wall extrusion (extrude_walls → wall_solids).
- **Door integration**: Resolve door positions (resolve_door_positions) before cutting openings (cut_openings) to ensure alignment.
- **Resource management**: Each processing step consumes one work unit; track remaining resources to avoid overuse.

## Execution Checklist
1. **Calibrate fragments**: 
   - `calibrate_east_sheet` → `east_metric`
   - `calibrate_west_sheet` → `west_metric`
2. **Stitch fragments**: 
   - `stitch_sheets` → `assembled_plan`
3. **Extract/split axes**: 
   - `extract_wall_axes` → `wall_axes`
   - `split_intersections` → `split_axes`
4. **Form wall network**: 
   - `weld_endpoints` → `wall_network`
5. **Generate walls**: 
   - `extrude_walls` → `wall_solids`
6. **Handle openings**: 
   - `resolve_door_positions` → `door_positions`
   - `cut_openings` → `walls_with_openings`
7. **Define rooms**: 
   - `trace_rooms` → `room_boundaries`
8. **Build floors**: 
   - `build_floor_slabs` → `floor_slabs`
9. **Final calibration**: 
   - `calibrate_mosaic` → `metric_mosaic`
10. **Publish**: 
    - `publish` (only after all artifacts are confirmed in `available_outputs`)

## Cautions
- **Irreversibility**: Once a processing step is executed, it cannot be repeated. Reusing completed operations voids the candidate.
- **Order dependency**: Steps must follow the sequence outlined in the workflow; deviations may result in missing outputs.
- **Inventory confirmation**: `publish` is irreversible and requires all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`, `assembled_plan`) to be confirmed in `available_outputs`.
- **Resource limits**: Track work units (starting at 12) and remaining calls (starting at 14) to avoid exceeding constraints.
- **Missing outputs**: If any required artifact (e.g., `walls_with_openings`) is missing, `publish` will fail.

Current observations and environment feedback always override this skill.