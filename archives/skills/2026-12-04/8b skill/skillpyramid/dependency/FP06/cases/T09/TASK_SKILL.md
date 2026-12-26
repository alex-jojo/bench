# Complete Model Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated walls, floors, and door openings using fragmented plans and validated prerequisites.

## Possible Strategies
1. Validate wall_solids and assembled_plan before resolving door positions
2. Sequentially build structural components (walls → openings → floors)
3. Calibrate fragments and register drawings in common frame
4. Resolve door positions using validated wall solids
5. Cut openings in walls based on resolved door positions
6. Trace rooms using walls with openings
7. Construct floor slabs after room boundaries are defined
8. Finalize with publication once all artifacts are available

## Retrieved Lessons
- **Validate Door Prerequisites**: Ensure wall_solids and assembled_plan are available before resolving door positions (validate-door-prerequisites)
- **Sequential Processing**: Follow the order: extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish (dependency-fp06-r10)
- **Prerequisite Validation**: Confirm wall_network and wall_solids before door position resolution (resolve-door-positions-dependency)
- **Resource Management**: Monitor work units (12 available) and avoid repeating completed operations

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to confirm starting_stock contains `assembled_plan` and `source_sheets`
2. **Validate Prerequisites**: Execute `validate-door-prerequisites` to confirm `wall_solids` and `assembled_plan` are available
3. **Resolve Door Positions**: Run `resolve_door_positions` to generate `door_positions` using validated wall solids
4. **Cut Wall Openings**: Execute `cut_openings` with `door_positions` and `wall_solids` to produce `walls_with_openings`
5. **Trace Room Boundaries**: Perform `trace_rooms` using `walls_with_openings` to identify `room_boundaries`
6. **Build Floor Slabs**: Run `build_floor_slabs` after confirming `room_boundaries` and `walls_with_openings`
7. **Final Inspection**: Use `inspect` to verify all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are in inventory
8. **Publish Model**: Execute `publish` to export the complete_model deliverable

## Cautions
- Work units are limited (12 available); optimize processing order to avoid shortages
- Cannot repeat completed operations or use missing inputs
- Submission requires all required outputs in inventory
- Validate prerequisites before critical steps (door resolution, wall openings)
- Monitor remaining calls (14 available) to avoid exceeding limits

Current observations and environment feedback always override this skill.