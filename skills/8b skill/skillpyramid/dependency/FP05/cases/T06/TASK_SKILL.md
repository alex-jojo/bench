# Resolve Door Positions from Fragmented Sheets

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate precise `door_positions` by aligning fragmented sheets, constructing a wall network, and resolving door openings in model coordinates.

## Possible Strategies
1. **Sheet Calibration and Stitching**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments, then stitch into `assembled_plan`.
2. **Wall Network Construction**: Build wall footprints, extrude walls, and resolve axes to create a coherent wall network.
3. **Door Position Resolution**: Use the wall network to locate openings and produce `door_positions`.

## Retrieved Lessons
- **Calibration First**: `calibrate_east_sheet` and `calibrate_west_sheet` ensure metric consistency before stitching.
- **Wall Network Dependency**: `resolve_door_positions` requires a fully constructed `wall_network` (via `weld_endpoints`).
- **Sequential Processing**: Steps must follow `stitch_sheets` → `build_wall_footprints` → `extrude_walls` → `extract_wall_axes` → `split_intersections` → `weld_endpoints`.

## Execution Checklist
1. **Stitch Sheets**: Execute `stitch_sheets` using `east_metric` and `west_metric` to produce `assembled_plan`.  
   - Check: `assembled_plan` in inventory.
2. **Build Wall Footprints**: Run `build_wall_footprints` on `source_sheets` to generate `wall_footprints`.  
   - Check: `wall_footprints` available.
3. **Extrude Walls**: Use `extrude_walls` on `wall_footprints` to create `wall_solids`.  
   - Check: `wall_solids` in inventory.
4. **Extract Axes**: Run `extract_wall_axes` on `wall_solids` to produce `wall_axes`.  
   - Check: `wall_axes` available.
5. **Split Intersections**: Execute `split_intersections` on `wall_axes` to get `split_axes`.  
   - Check: `split_axes` in inventory.
6. **Weld Endpoints**: Use `weld_endpoints` on `split_axes` to form `wall_network`.  
   - Check: `wall_network` available.
7. **Resolve Door Positions**: Run `resolve_door_positions` on `wall_network` to generate `door_positions`.  
   - Check: `door_positions` in inventory.
8. **Publish**: Use `publish` to deliver `door_positions` if all steps succeed.  
   - Check: `door_positions` exists and `remaining_calls` > 0.

## Cautions
- **Missing Prerequisites**: Fails if any prior step (e.g., `wall_network`) is missing.
- **No Repeats**: Cannot rerun completed steps (e.g., `stitch_sheets`).
- **Resource Limits**: Ensure `work_units` suffice for all operations (max 12 units).
- **Order Sensitivity**: Steps must follow the sequence to avoid dependency errors.
Current observations and environment feedback always override this skill.