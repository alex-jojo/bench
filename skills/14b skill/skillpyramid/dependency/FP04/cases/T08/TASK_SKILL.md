# Room Floor Slab Delivery  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs (`floor_slabs`) for every enclosed room in a floor plan, using source sheets as input.  

## Possible Strategies  
1. **Assemble the plan**: Stitch source sheets into an `assembled_plan`.  
2. **Process wall geometry**: Extract and split wall axes, then weld endpoints to form a `wall_network`.  
3. **Identify room boundaries**: Use `trace_rooms` to detect enclosed spaces.  
4. **Construct slabs**: Execute `build_floor_slabs` after confirming room boundaries.  
5. **Submit deliverable**: Use `publish` only when `floor_slabs` is confirmed in inventory.  

## Retrieved Lessons  
- **dependency-fp04-r03**: Assembled plans are prerequisites for slab generation.  
- **dependency-fp04-r11**: Room enclosure detection must precede slab fabrication.  
- **dependency-fp04-r15**: Slab construction requires complete wall network topology.  
- **floor-plan-model-assembly-schema**: Structural components (e.g., `wall_network`, `room_boundaries`) must be calibrated before functional output.  

## Execution Checklist  
1. **Stitch source sheets**: Use `stitch_sheets` to combine `source_sheets` into `assembled_plan`.  
2. **Extract wall axes**: Run `extract_wall_axes` to generate `wall_axes`.  
3. **Split intersections**: Execute `split_intersections` to produce `split_axes`.  
4. **Weld endpoints**: Use `weld_endpoints` to create `wall_network`.  
5. **Trace rooms**: Run `trace_rooms` to identify `room_boundaries`.  
6. **Build floor slabs**: Execute `build_floor_slabs` to generate `floor_slabs`.  
7. **Publish deliverable**: Confirm `floor_slabs` is in inventory, then use `publish`.  

## Cautions  
- Avoid recalibrating already-processed sheets (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) if `assembled_plan` is already in starting_stock.  
- Ensure `wall_network` is complete before `trace_rooms` to avoid invalid room boundaries.  
- Verify sufficient work units are available for `build_floor_slabs` (requires 1 work unit).  
- Conflicting dependencies (e.g., `extrude_walls` prerequisites) may vary by environment; prioritize observed success paths.  

Current observations and environment feedback always override this skill.