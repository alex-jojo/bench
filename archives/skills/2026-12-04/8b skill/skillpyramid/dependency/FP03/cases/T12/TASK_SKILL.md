# Complete Floor-Plan Model with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a floor-plan model with integrated door openings by sequentially processing wall/floor construction, door position resolution, and opening creation using available outputs and resource constraints.

## Possible Strategies
1. Verify required outputs (floor_slabs, wall_solids, walls_with_openings) are in inventory
2. Process wall solids and floor slabs
3. Resolve door positions with room boundaries
4. Cut openings in wall solids
5. Publish complete model

## Retrieved Lessons
- **Dependency-fp03-r18**: Use room boundaries and assembled plan for door positioning
- **Dependency-fp03-r15**: Integrate wall data with room boundaries for door resolution
- **Dependency-fp03-r19**: Sequential calibration and wall extrusion workflow
- **Dependency-fp03-r17**: Cut openings requires door positions and wall solids
- **Dependency-fp03-r04**: Share room boundary data across operations

## Execution Checklist
1. **Verify Inventory**: Confirm `wall_solids` and `floor_slabs` are missing from inventory
2. **Extrude Walls**: Execute `extrude_walls` to produce `wall_solids` (1 work unit)
3. **Cut Openings**: Use `cut_openings` with `door_positions` (from starting stock) and `wall_solids` to generate `walls_with_openings` (1 work unit)
4. **Build Floor Slabs**: Run `build_floor_slabs` to create `floor_slabs` (1 work unit)
5. **Publish**: Use `publish` once all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`) are confirmed in inventory (0 work units)

## Cautions
- Limited work units (12) require efficient processing: 3 units for core operations, 9 remaining for verification
- Missing dependencies will void the candidate (e.g., missing `wall_solids` or `door_positions`)
- Must verify all required outputs before submission
- Cannot repeat completed processing (e.g., re-extruding walls after `wall_solids` is created)
- Starting stock includes `door_positions` but requires validation before use
- Ensure `wall_network` and `room_boundaries` are present for spatial alignment