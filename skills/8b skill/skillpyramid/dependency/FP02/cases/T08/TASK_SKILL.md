# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms by sequentially preparing spatial data, calibrating fragments, and constructing slabs as the final deliverable.

## Possible Strategies
1. Trace room boundaries to identify enclosed spaces
2. Extract and resolve wall axes/intersections to form a coherent wall network
3. Calibrate spatial fragments to create an assembled plan
4. Extrude walls and cut openings for door positions
5. Construct floor slabs using room boundaries as a basis

## Retrieved Lessons
- **Sequential Wall/Room Preparation** (dependency-fp02-r11): Requires `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` to ensure wall structures are defined before slab construction.
- **Floor Slabs as Publication Prerequisite** (dependency-fp02-r08): Confirms `build_floor_slabs` must execute before `publish` due to explicit deliverable requirements.
- **Slab Construction Dependency** (dependency-fp02-r15): Validates `build_floor_slabs` is independent of wall extrusion/door positioning steps.

## Execution Checklist
1. **Trace Rooms**: Use `trace_rooms` to produce `room_boundaries` (required for slab construction)
2. **Extract Wall Axes**: Execute `extract_wall_axes` to generate `wall_axes`
3. **Split Intersections**: Run `split_intersections` to create `split_axes`
4. **Weld Endpoints**: Use `weld_endpoints` to form `wall_network`
5. **Extrude Walls**: Call `extrude_walls` to produce `wall_solids`
6. **Resolve Door Positions**: Execute `resolve_door_positions` to get `door_positions`
7. **Cut Openings**: Use `cut_openings` to create `walls_with_openings`
8. **Build Floor Slabs**: Run `build_floor_slabs` to generate `floor_slabs` (required for publication)
9. **Inspect Inventory**: Use `inspect` to confirm `floor_slabs` is present
10. **Publish Deliverable**: Execute `publish` to submit `floor_slabs`

## Cautions
- Missing any prior step (e.g., untraced rooms or unsplit axes) will prevent successful slab construction
- Verify all spatial calibration steps complete before executing `build_floor_slabs`
- Do not attempt publication without explicitly calling `build_floor_slabs`

Current observations and environment feedback always override this skill.