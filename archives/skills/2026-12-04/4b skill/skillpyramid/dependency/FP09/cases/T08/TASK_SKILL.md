# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using the supplied drawing fragments and required processing steps.

## Possible Strategies
1. Stitch east and west fragments into an assembled plan.
2. Calibrate the assembled plan to create a unified coordinate system.
3. Trace room boundaries to define enclosed spaces.
4. Use room boundaries to build floor slabs.

## Retrieved Lessons
- **architectural-model-construction-pattern-workflow**: Requires sequential processing of fragments, axes, walls, and openings to generate deliverables.
- **dependency-fp09-r02**: Mandates calibrating fragments, stitching, axis processing, and room tracing before floor slab generation.
- **dependency-fp09-r09**: Confirms that tracing rooms and building floor slabs in sequence produces valid outputs.

## Execution Checklist
1. **Stitch Sheets**: Call `stitch_sheets` to combine east and west fragments into an assembled plan.  
   - Required input: `source_sheets` (from starting_stock).  
   - Output: `assembled_plan`.  

2. **Calibrate Mosaic**: Call `calibrate_mosaic` to align the assembled plan.  
   - Required input: `assembled_plan`.  
   - Output: `metric_mosaic`.  

3. **Trace Rooms**: Call `trace_rooms` to extract room boundaries.  
   - Required input: `metric_mosaic`.  
   - Output: `room_boundaries`.  

4. **Build Floor Slabs**: Call `build_floor_slabs` to generate floor slabs for each room.  
   - Required input: `room_boundaries`.  
   - Output: `floor_slabs`.  

5. **Publish**: Call `publish` only when `floor_slabs` is confirmed in `available_outputs`.  
   - Required input: `floor_slabs`.  
   - Output: Completion of the work order.  

## Cautions
- Ensure `stitch_sheets` and `calibrate_mosaic` are completed before tracing rooms.  
- Avoid repeating operations like `stitch_sheets` if `assembled_plan` is already in starting_stock.  
- Missing `room_boundaries` or `floor_slabs` invalidates the `publish` step.  
- Use `inspect` to verify all outputs are in `available_outputs` before publishing.  

Current observations and environment feedback always override this skill.