# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Wall Model Assembly with Openings (TASK_CLASS) to deliver `walls_with_openings` by generating wall network topology, resolving door positions, and cutting openings in sequence.

## Possible Strategies
1. **Wall Network Generation**: Use `weld_endpoints` to join wall axes into a continuous network
2. **Room Boundary Derivation**: Use `trace_rooms` to identify enclosed spaces from the wall network
3. **Door Positioning**: Use `resolve_door_positions` with assembled plan and room boundaries
4. **Wall Extrusion**: Use `extrude_walls` to create full-height wall solids
5. **Opening Creation**: Use `cut_openings` to finalize wall geometry with door cutouts

## Retrieved Lessons
- **dependency-fp11-r04**: Confirmed sequence: `extrude_walls` → `resolve_door_positions` → `cut_openings` is required for valid wall solid output
- **dependency-fp11-r16**: Room boundaries must be generated before door positioning to ensure accurate opening placement
- **dependency-fp11-r09**: Final verification requires confirming both `floor_slabs` and `walls_with_openings` in inventory before publishing

## Execution Checklist
1. **Verify Starting Stock**: Confirm `wall_axes`, `assembled_plan`, and `split_axes` are available
2. **Generate Wall Network**: 
   - Use `weld_endpoints` with `wall_axes` to create continuous wall segments
3. **Derive Room Boundaries**:
   - Use `trace_rooms` on the resulting `wall_network` to identify enclosed spaces
4. **Resolve Door Positions**:
   - Use `resolve_door_positions` with `assembled_plan` and generated `room_boundaries`
5. **Extrude Walls**:
   - Use `extrude_walls` with `wall_axes` to generate full-height wall solids
6. **Cut Scheduled Openings**:
   - Use `cut_openings` with `wall_solids` and `door_positions` to create final wall geometry
7. **Final Verification**:
   - Confirm `walls_with_openings` exists in inventory
   - Ensure all required outputs are complete before using `publish`

## Cautions
- **Sequential Processing Required**: Door positioning must occur before wall cutting operations
- **Resource Constraints**: Verify sufficient work units remain for extrusion and cutting steps
- **Geometry Validation**: Fails if wall network contains gaps or self-intersections
- **Input Dependencies**: Cannot proceed without confirmed `split_axes` and `assembled_plan` outputs
- **Inventory Checks**: Always verify `walls_with_openings` is present before final submission

Current observations and environment feedback always override this skill.