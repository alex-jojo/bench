# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors and walls, including all scheduled door openings, using calibrated drawing fragments and validated processing steps.

## Possible Strategies
1. Reuse wall preparation sequence to generate walls_with_openings and wall_network
2. Trace room boundaries using existing wall data
3. Build floor slabs after wall preparation completion
4. Finalize model with publication when all required outputs are available

## Retrieved Lessons
- **dependency-fp06-r10**: Wall preparation sequence provides essential wall outputs (walls_with_openings, wall_network) required for room tracing and floor slab construction
- **dependency-fp06-r14**: Sequential processing (wall preparation → room tracing → floor slabs → publish) reliably produces complete_model
- **dependency-fp06-r03**: Floor slabs must be built after complete wall preparation with openings
- **dependency-fp06-r16**: Final publication requires all outputs (floor_slabs, walls_with_openings, room_boundaries, metric_mosaic, assembled_plan)

## Execution Checklist
1. **Verify Starting Stock**: Confirm `assembled_plan` and `source_sheets` are available
2. **Reuse Wall Preparation**: 
   - Execute `wall-preparation-sequence` to produce `walls_with_openings`, `wall_network`, and `door_positions`
3. **Trace Rooms**: 
   - Use `trace_rooms` to identify `room_boundaries` from wall data
4. **Build Floor Slabs**: 
   - Run `build_floor_slabs` to generate floor slabs
5. **Finalize Model**: 
   - Call `publish` only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed in inventory

## Cautions
- Work units limited to 12 - avoid redundant processing
- Must complete wall preparation before floor slabs
- Door positions require wall solids as input
- Submission requires all outputs in inventory
- Cannot repeat completed processing steps
- Calibration steps (east/west sheets) may be required if metric_mosaic is missing
- Verify `assembled_plan` and `metric_mosaic` are present before final publication

Current observations and environment feedback always override this skill.