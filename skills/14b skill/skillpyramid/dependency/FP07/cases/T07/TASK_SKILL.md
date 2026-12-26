# Wall Model with Openings Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural modeling to deliver walls with scheduled openings, using shared pipelines for wall network and room boundary processing.

## Possible Strategies
1. Calibrate missing drawing fragments (east_metric if absent)
2. Stitch fragments into a unified plan
3. Process wall axes through shared pipeline to form network topology
4. Generate wall solids and locate door positions
5. Cut openings in wall solids using resolved positions

## Retrieved Lessons
- **dependency-fp07-r06**: Shared pipeline reuse for wall networks and room boundaries ensures efficient processing of wall axes and footprints
- **dependency-fp07-r11**: Calibration workflow aligns drawing fragments and ensures metric consistency before door positioning
- **dependency-fp07-r16**: Completion workflow confirms required outputs (walls_with_openings and floor_slabs) must be verified before submission

## Execution Checklist
1. **Check Starting Stock**: Confirm west_metric is available (already present per task instruction)
2. **Calibrate East Fragment**: If east_metric is missing, execute `calibrate_east_sheet`
3. **Stitch Fragments**: Use `stitch_sheets` with source_sheets and calibrated metrics to produce assembled_plan
4. **Extract Wall Axes**: Run `extract_wall_axes` to get wall_axes
5. **Process Wall Network**: 
   - Execute `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` 
   - This creates wall_network and room_boundaries (shared pipeline)
6. **Generate Wall Solids**: Use `extrude_walls` with wall_network to produce wall_solids
7. **Resolve Door Positions**: Run `resolve_door_positions` using room_boundaries to get door_positions
8. **Cut Openings**: Execute `cut_openings` with wall_solids and door_positions to produce walls_with_openings
9. **Verify Inventory**: Confirm walls_with_openings is in available_outputs
10. **Publish Deliverable**: Use `publish` when all required outputs are confirmed

## Cautions
- Avoid re-calibrating west_metric as it's already in starting_stock
- Verify wall_network completion before extruding walls
- Ensure door_positions are resolved before cutting openings
- Do not repeat operations already in starting_stock (e.g., west_metric)
- Submission via `publish` is only valid when walls_with_openings is confirmed in inventory

Current observations and environment feedback always override this skill.