# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floor slabs, walls, and door openings using calibrated drawings and sequential processing.

## Possible Strategies
1. Trace rooms to define boundaries
2. Build floor slabs from room boundaries
3. Extrude walls from networked footprints
4. Cut openings using pre-existing door positions
5. Verify all components before final publication

## Retrieved Lessons
- **Wall Openings Workflow**: Requires wall_network and door_positions as inputs
- **Resource Optimization**: Limited work units (12) require efficient processing order
- **Pre-Existing Artifacts**: door_positions is already available in starting stock
- **Sequential Dependencies**: Floor slabs must be built before final publication

## Execution Checklist
1. **Trace Rooms** - Use `trace_rooms` to generate `room_boundaries` (required for floor slabs)
2. **Build Floor Slabs** - Execute `build_floor_slabs` with `room_boundaries` to create `floor_slabs`
3. **Extrude Walls** - Apply `extrude_walls` to `wall_network` (from starting stock) to produce `wall_solids`
4. **Cut Openings** - Use `cut_openings` with `wall_solids` and pre-existing `door_positions` to generate `walls_with_openings`
5. **Verify Inventory** - Confirm `floor_slabs`, `walls_with_openings`, and `room_boundaries` are available
6. **Publish** - Execute `publish` when all required outputs are in inventory

## Cautions
- Work units are limited (12): Optimize processing order to avoid exhaustion
- Cannot reuse completed operations (single-use tools)
- Missing inputs (e.g., missing `room_boundaries`) will void the candidate
- Pre-existing `door_positions` eliminates need for `resolve_door_positions`

Current observations and environment feedback always override this skill.