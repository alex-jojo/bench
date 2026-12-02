# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with integrated floor slabs, extruded walls, and scheduled door openings using sequential processing and dependency validation.

## Possible Strategies
1. Trace room boundaries from source sheets to establish spatial relationships
2. Build floor slabs based on room footprints for foundational structure
3. Extrude walls to create full-height solids for vertical construction
4. Resolve door positions using room boundaries and wall data for accurate openings
5. Cut openings in walls at resolved door positions to finalize wall structures
6. Verify all components are integrated before final publication

## Retrieved Lessons
- **Wall Extrusion Dependency**: Extrude walls (`extrude_walls`) must precede door opening cuts (`cut_openings`) to ensure wall solids are available
- **Room Boundary Integration**: Door position resolution (`resolve_door_positions`) requires both room boundaries (`room_boundaries`) and wall data (`wall_solids`)
- **Sequential Validation**: Each step must confirm previous outputs are in `available_outputs` before proceeding
- **Final Publication Check**: `publish` is only valid when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed

## Execution Checklist
1. **Trace Rooms**: Execute `trace-rooms` to generate `room_boundaries` from `wall_network`
2. **Inspect Inventory**: Use `inspect` to confirm `room_boundaries` is in `available_outputs`
3. **Build Floor Slabs**: Run `build_floor_slabs` using `room_boundaries` for alignment
4. **Extrude Walls**: Execute `extrude_walls` to create `wall_solids` from `wall_footprints`
5. **Resolve Doors**: Run `resolve_door_positions` with `wall_solids` and `room_boundaries`
6. **Cut Openings**: Apply `cut_openings` to generate `walls_with_openings` from `door_positions`
7. **Final Inspection**: Use `inspect` to verify all required outputs are present
8. **Publish Model**: Execute `publish` when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed

## Cautions
- Missing inputs like `wall_network` or `room_boundaries` will void the model
- Cannot repeat processing steps due to single-use constraints
- Resource limits (12 work units) may restrict parallel operations
- Final submission requires all three key outputs: floor slabs, walls with openings, and room boundaries
- Starting stock with `assembled_plan` may eliminate calibration steps
Current observations and environment feedback always override this skill.