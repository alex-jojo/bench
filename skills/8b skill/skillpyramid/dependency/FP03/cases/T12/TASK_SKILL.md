# Complete Architectural Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with walls, rooms, floor slabs, and scheduled door openings using sequential processing of wall networks, room boundaries, and structural elements.

## Possible Strategies
1. **Wall Network Preparation**: Use existing `wall_network` from starting_stock to avoid redundant processing.
2. **Extrude Walls**: Generate `wall_solids` from the network to enable door openings.
3. **Integrate Openings**: Use pre-existing `door_positions` to cut openings into walls.
4. **Construct Floors**: Build floor slabs based on room boundaries derived from the wall network.
5. **Final Validation**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`) before publication.

## Retrieved Lessons
- **Dependency Prioritization**: `extrude_walls` must precede `cut_openings` (dependency-fp03-r09).
- **Floor Slabs as Precondition**: `build_floor_slabs` is critical for model completeness (dependency-fp03-r02).
- **Wall Network Flow**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` ensures valid network (dependency-fp03-r11).
- **Door Alignment**: `resolve_door_positions` must align with `wall_solids` before cutting openings (dependency-fp03-r14).

## Execution Checklist
- **Check `wall_network` Availability**: Confirm `wall_network` exists in starting_stock.
- **Extrude Walls**: Use `extrude_walls` to produce `wall_solids` (required for openings).
- **Cut Openings**: Execute `cut_openings` with existing `door_positions` to generate `walls_with_openings`.
- **Build Floor Slabs**: Run `build_floor_slabs` to create `floor_slabs` from room boundaries.
- **Verify Outputs**: Ensure `floor_slabs` and `walls_with_openings` are in `available_outputs`.
- **Publish**: Use `publish` only after confirming all required outputs are present.

## Cautions
- **Avoid Redundant Processing**: Do not re-extrude walls or re-resolve door positions if outputs already exist.
- **Order Sensitivity**: Missing `wall_solids` or `floor_slabs` voids the candidate (dependency-fp03-r02).
- **Resource Limits**: Monitor remaining calls (14) and work units (12) to avoid exceeding limits.
- **Dependency Risks**: If `wall_solids` or `floor_slabs` are missing, the publication will fail.

Current observations and environment feedback always override this skill.