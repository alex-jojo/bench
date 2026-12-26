# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver structural walls with all scheduled openings cut (`walls_with_openings`) by leveraging preprocessed plan data and executing task-specific operations.

## Possible Strategies
1. Reuse plan preparation workflow to ensure foundational plan data is available
2. Generate wall network and room boundaries if missing
3. Extrude walls to create solids
4. Resolve door positions
5. Cut openings in wall solids
6. Submit deliverable when all required outputs are confirmed

## Retrieved Lessons
- **plan-preparation-workflow** provides essential plan data (assembled_plan, split_axes, wall_network, room_boundaries) through calibration, axis processing, and room tracing
- **dependency-fp01-r17** demonstrates that wall model construction requires wall footprint generation, extrusion, and opening resolution
- **dependency-fp01-r05** shows that opening fabrication depends on wall_solids and door_positions generated after plan preparation

## Execution Checklist
1. **Verify foundational plan data**:
   - Confirm `assembled_plan` and `split_axes` are in starting_stock
   - If `wall_network` is missing, execute `weld_endpoints` to join wall axes into a network
   - If `room_boundaries` is missing, execute `trace_rooms` to identify enclosed rooms

2. **Generate wall solids**:
   - Execute `extrude_walls` to create full-height wall solids (`wall_solids`)

3. **Resolve door positions**:
   - Execute `resolve_door_positions` to locate openings in model coordinates (`door_positions`)

4. **Cut wall openings**:
   - Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`

5. **Final verification**:
   - Confirm `walls_with_openings` is in inventory
   - Use `publish` only when all required outputs are confirmed

## Cautions
- Do not repeat operations already in starting_stock (e.g., `split_intersections`, `stitch_sheets`)
- Ensure `wall_network` is built before extrusion
- Verify `door_positions` are generated before cutting openings
- Avoid invalid operations like `build_floor_slabs` or `calibrate_mosaic` which are unrelated to this deliverable

Current observations and environment feedback always override this skill.