# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model with rooms, walls, and door openings by verifying existing outputs, building missing components sequentially, and publishing the final deliverable.

## Possible Strategies
1. **Verify Starting Inventory**: Confirm the presence of `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_footprints`, and `wall_network` from the starting stock.
2. **Build Missing Components**:
   - If `floor_slabs` are missing, use `build_floor_slabs` to create them.
   - Use `extrude_walls` to generate `wall_solids` from existing `wall_footprints`.
3. **Resolve and Cut Openings**:
   - Use `resolve_door_positions` to align door openings with `wall_solids` and `door_positions`.
   - Apply `cut_openings` to create `walls_with_openings` using `wall_solids` and `door_positions`.
4. **Final Validation**: Ensure all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) are present.
5. **Publish**: Use `publish` to export the `complete_model` once all artifacts are confirmed.

## Retrieved Lessons
- **Sequential Dependencies**: `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (dependency-fp04-r16).
- **Wall Openings Requirement**: `extrude_walls` and `resolve_door_positions` are prerequisites for `cut_openings` (dependency-fp04-r08).
- **Inventory Validation**: Starting stock includes `wall_network`, `room_boundaries`, and `door_positions`, which are critical for resolving door positions and extruding walls (dependency-fp04-r10).

## Execution Checklist
1. **Confirm Starting Inventory**:
   - Check if `floor_slabs` are present. If not, execute `build_floor_slabs`.
   - Verify `wall_footprints` and `wall_network` are available (already in starting stock).
2. **Extrude Walls**:
   - Execute `extrude_walls` to generate `wall_solids` (requires `wall_footprints`).
3. **Resolve Door Positions**:
   - Run `resolve_door_positions` (requires `wall_solids` and `door_positions` from starting stock).
4. **Cut Openings**:
   - Apply `cut_openings` (requires `wall_solids` and `door_positions`).
5. **Final Validation**:
   - Ensure `floor_slabs`, `walls_with_openings`, `assembled_plan`, and `metric_mosaic` are in `available_outputs`.
6. **Publish**:
   - Use `publish` only if all required outputs are confirmed.

## Cautions
- **Work Unit Limitation**: 12 work units are available; avoid redundant steps to conserve resources.
- **No Repeats**: Cannot re-execute completed operations (e.g., `extrude_walls` after `wall_solids` is already present).
- **Dependency Risks**: Missing inputs (e.g., `wall_solids` for `resolve_door_positions`) will void the candidate.
- **Order Sensitivity**: `extrude_walls` must precede `resolve_door_positions`, which must precede `cut_openings`.

Current observations and environment feedback always override this skill.