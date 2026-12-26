# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-modeling task to deliver `complete_model` with room floors and walls with door openings, reusing existing outputs and following resource constraints.

## Possible Strategies
1. Verify starting_stock completeness (east_metric, source_sheets)
2. Assemble plan geometry via stitch_sheets if needed
3. Process wall structure through axes extraction, splitting, welding
4. Trace rooms for room boundaries
5. Implement door openings through positioning and cutting
6. Finalize floor elements and submit

## Retrieved Lessons
- dependency-fp03-r14: Room boundary tracing is required for structural alignment and floor slab creation
- dependency-fp03-r16: Work unit allocation must account for 12 units across operations
- dependency-fp03-r18: Sequential processing ensures dependencies are met (wall_network → room_boundaries → floor_slabs)

## Execution Checklist
1. **Check inventory**: Confirm presence of east_metric and source_sheets in starting_stock
2. **Assemble plan**: If assembled_plan not in inventory, use `stitch_sheets` on source_sheets
3. **Extract geometry**: 
   - Run `extract_wall_axes` on assembled_plan
   - Apply `split_intersections` to wall_axes
4. **Form wall network**: 
   - Execute `weld_endpoints` on split_axes to create wall_network
5. **Trace rooms**: 
   - Use [reuse skill: trace-rooms-for-room-boundaries] on wall_network to produce room_boundaries
6. **Build walls**:
   - Run `build_wall_footprints`
   - Execute `extrude_walls` to generate wall_solids
7. **Implement doors**:
   - Use `resolve_door_positions` on wall_solids and room_boundaries
   - Apply `cut_openings` to create walls_with_openings
8. **Finalize floors**:
   - Run `build_floor_slabs` using room_boundaries
9. **Verify completion**:
   - Ensure floor_slabs and walls_with_openings are in confirmed inventory
10. **Submit**: Use `publish` only when all required outputs are present

## Cautions
- Avoid recalibrating fragments already in starting_stock (e.g., east_metric)
- Ensure door positioning (`resolve_door_positions`) precedes wall cutting (`cut_openings`)
- Verify work_units (12 available) before executing resource-intensive operations
- Do not repeat operations already in starting_stock (e.g., wall_network, split_axes)
- Check inventory after each step to prevent invalid submission

Current observations and environment feedback always override this skill.