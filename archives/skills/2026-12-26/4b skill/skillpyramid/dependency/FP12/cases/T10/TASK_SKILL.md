# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates by calibrating drawing fragments, assembling the plan, and using wall network data to generate accurate door positions.

## Possible Strategies
1. **Calibrate Drawing Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align the east and west fragments.  
2. **Assemble the Plan**: Stitch the fragments into a unified plan using `stitch_sheets`.  
3. **Extract Wall Axes**: Use `extract_wall_axes` and `split_intersections` to define wall network boundaries.  
4. **Weld Endpoints**: Combine wall axes into a coherent network via `weld_endpoints`.  
5. **Trace Rooms**: Identify room boundaries with `trace_rooms` to inform wall placement.  
6. **Build Floor Slabs**: Generate floor slabs using `build_floor_slabs`.  
7. **Extrude Walls**: Create full-height wall solids with `extrude_walls`.  
8. **Resolve Door Positions**: Locate openings in model coordinates via `resolve_door_positions`.  
9. **Publish**: Confirm `door_positions` is in the inventory and use `publish` to finalize the deliverable.

## Retrieved Lessons
- **Sequential Workflow**: Follow the order from `sequential-floor-plan-construction` to ensure dependencies (e.g., wall axes, floor slabs) are resolved before door positioning.  
- **Sheet Calibration**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to ensure fragments align before stitching.  
- **Axis Extraction**: `extract_wall_axes` and `split_intersections` are critical for defining wall networks that inform door placement.  

## Execution Checklist
1. **Calibrate East and West Sheets**:  
   - Run `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments.  
2. **Stitch Fragments**:  
   - Use `stitch_sheets` to create an assembled plan.  
3. **Extract and Split Axes**:  
   - Execute `extract_wall_axes` and `split_intersections` to define wall network boundaries.  
4. **Weld Endpoints**:  
   - Run `weld_endpoints` to join wall axes into a cohesive network.  
5. **Trace Rooms**:  
   - Use `trace_rooms` to identify room boundaries.  
6. **Build Floor Slabs**:  
   - Generate `floor_slabs` via `build_floor_slabs`.  
7. **Extrude Walls**:  
   - Create `wall_solids` with `extrude_walls`.  
8. **Resolve Door Positions**:  
   - Run `resolve_door_positions` to generate `door_positions`.  
9. **Publish**:  
   - Confirm `door_positions` is in the inventory and execute `publish`.  

## Cautions
- **Prerequisite Completion**: Ensure all prior steps (e.g., calibration, stitching) are completed before resolving door positions.  
- **No Repeats**: Avoid reusing already executed tools (e.g., `calibrate_east_sheet` if already run).  
- **Inventory Check**: Only publish when `door_positions` is confirmed in the inventory.  
- **Single-Use Tools**: Do not repeat processing steps like `extrude_walls` or `resolve_door_positions` once completed.  

Current observations and environment feedback always override this skill.