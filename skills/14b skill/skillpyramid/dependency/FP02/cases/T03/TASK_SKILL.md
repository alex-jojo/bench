# Room Floor Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for enclosed rooms using pre-assembled plan data and metric calibration

## Possible Strategies
1. Use pre-existing wall_network to trace room boundaries
2. Generate floor slabs from room boundaries and metric_mosaic
3. Confirm deliverable completeness before submission

## Retrieved Lessons
- **dependency-fp02-r11**: Room boundaries must be explicitly traced from wall_network even if split_axes and wall_axes are pre-existing
- **dependency-fp02-r05**: Room boundary tracing requires wall_network connectivity before slab generation
- **dependency-fp02-r12**: Metric_mosaic must be available for calibration context during slab generation

## Execution Checklist
1. Confirm `wall_network` is in inventory (already present in starting_stock)
2. If `room_boundaries` not in inventory:
   - Execute `trace_rooms` to generate room boundaries from wall_network
3. Once `room_boundaries` is available:
   - Execute `build_floor_slabs` to create floor slabs
4. Verify `floor_slabs` is in inventory
5. Use `publish` to submit deliverable when all required outputs are confirmed

## Cautions
- Do not reprocess `wall_network` or `split_axes` as they are already in starting_stock
- Ensure `room_boundaries` are generated before slab creation
- Verify `metric_mosaic` is available for calibration context
- Never repeat operations that have already been completed (e.g., extrude_walls, calibrate_sheets)
- Publication requires all required outputs (`floor_slabs`, `assembled_plan`, `metric_mosaic`) to be confirmed in inventory

Current observations and environment feedback always override this skill.