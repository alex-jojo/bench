# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using calibrated fragments and wall processing steps to generate the required `door_positions` output.

## Possible Strategies
1. **Calibrate Fragments**: Use existing `east_metric` and `west_metric` to create a unified plan.
2. **Assemble Plan**: Stitch calibrated fragments into an `assembled_plan`.
3. **Extract Wall Axes**: Derive wall axes from the assembled plan.
4. **Process Wall Network**: Split axes, weld endpoints, and trace rooms to establish wall geometry.
5. **Build Wall Solids**: Generate full-height wall solids from footprints.
6. **Resolve Positions**: Use wall solids to determine door positions in model coordinates.
7. **Publish Output**: Export the `door_positions` once confirmed.

## Retrieved Lessons
- **Calibration Dependency**: `resolve_door_positions` requires calibrated fragments (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`).  
- **Wall Geometry Prerequisite**: Wall solids (`wall_solids`) must exist before resolving door positions.  
- **Sequential Processing**: Wall footprints must be extruded into solids (`extrude_walls`) before door positioning.  
- **Network Integrity**: Wall axes (`wall_axes`), split intersections (`split_axes`), and traced rooms (`room_boundaries`) are critical for accurate door placement.  

## Execution Checklist
1. **Confirm Calibration**: Ensure `east_metric` and `west_metric` are in inventory (already provided in starting_stock).  
2. **Stitch Sheets**: Use `stitch_sheets` to produce `assembled_plan`.  
3. **Extract Axes**: Run `extract_wall_axes` to generate `wall_axes`.  
4. **Split Intersections**: Apply `split_intersections` to create `split_axes`.  
5. **Weld Endpoints**: Use `weld_endpoints` to form `wall_network`.  
6. **Trace Rooms**: Execute `trace_rooms` to produce `room_boundaries`.  
7. **Build Footprints**: Run `build_wall_footprints` to generate wall footprints.  
8. **Extrude Walls**: Use `extrude_walls` to create `wall_solids` (required for door positioning).  
9. **Resolve Positions**: Invoke `resolve_door_positions` to generate `door_positions`.  
10. **Publish Output**: Use `publish` once `door_positions` is confirmed in inventory.  

## Cautions
- **Missing Wall Solids**: `resolve_door_positions` fails without `wall_solids` (ensure `extrude_walls` is completed).  
- **Fragment Availability**: Starting_stock includes `east_metric` and `west_metric`, but `source_sheets` may require stitching before calibration.  
- **Order Sensitivity**: Skipping wall geometry steps (e.g., `split_intersections`) may invalidate door positioning accuracy.  
- **Resource Limits**: Monitor work units (12 available) to avoid exceeding limits during extrusion or calibration.  

Current observations and environment feedback always override this skill.