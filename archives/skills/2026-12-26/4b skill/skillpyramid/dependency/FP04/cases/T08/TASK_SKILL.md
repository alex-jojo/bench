# Floor Slab Assembly for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using sequential calibration, stitching, and room tracing workflows. The final output must be confirmed in the inventory before publication.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align the drawing fragments.
2. **Stitch Fragments**: Apply `stitch_sheets` to create a unified assembled plan.
3. **Trace Rooms**: Execute `trace_rooms` to identify room boundaries.
4. **Build Floor Slabs**: Use `build_floor_slabs` to generate the required output.

## Retrieved Lessons
- **sequential-architectural-model-construction**: Follow sequential tool application to ensure dependencies (e.g., calibration before stitching, room tracing before floor slabs).
- **dependency-fp04-r07**: Focus on room-specific outputs (e.g., `floor_slabs`) and ensure `build_floor_slabs` is executed when room boundaries are confirmed.
- **dependency-fp04-r12**: Coordinate fragments (`stitch_sheets`) and ensure all required outputs are present before publication.

## Execution Checklist
1. **Calibrate East and West Sheets**  
   - Use `calibrate_east_sheet` to produce `east_metric`.  
   - Use `calibrate_west_sheet` to produce `west_metric`.  

2. **Stitch Fragments**  
   - Use `stitch_sheets` to produce `assembled_plan`.  

3. **Trace Rooms**  
   - Use `trace_rooms` to produce `room_boundaries`.  

4. **Build Floor Slabs**  
   - Use `build_floor_slabs` to produce `floor_slabs`.  

5. **Publish**  
   - Use `publish` only when `floor_slabs` is confirmed in `available_outputs`.  

## Cautions
- **Order Dependencies**: Calibration must precede stitching, and room tracing must occur before floor slabs.  
- **Resource Constraints**: Ensure sufficient work units (12 available) and avoid redundant processing of already completed steps.  
- **Publication Threshold**: `publish` is invalid if `floor_slabs` is missing from the inventory.  
- **Missing Outputs**: If `floor_slabs` is absent, verify that `build_floor_slabs` was executed after `room_boundaries` are confirmed.  

Current observations and environment feedback always override this skill.