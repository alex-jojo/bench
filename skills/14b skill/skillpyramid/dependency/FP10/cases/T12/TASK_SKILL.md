# Floor-Wall Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model assembly for deliverables requiring `floor_slabs` and `walls_with_openings` as components of a `complete_model`, leveraging pre-existing structural data in starting_stock.

## Possible Strategies
1. **Structural Foundation First**: Build floor slabs from room boundaries, then generate wall solids from wall networks.
2. **Opening Alignment**: Use pre-located door positions to cut openings in wall solids.
3. **Inventory Validation**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`) are present before submission.

## Retrieved Lessons
- **wall-component-assembly-sequence**: Confirms the dependency chain `extrude_walls` → `cut_openings` for wall solids with openings.
- **dependency-fp10-r09**: Highlights that omitting `extrude_walls`/`cut_openings` invalidates the deliverable.
- **dependency-fp10-r14**: Validates that `trace_rooms` must precede floor/wall construction, but room boundaries are already present in starting_stock.

## Execution Checklist
1. **Verify Structural Foundations**:
   - Confirm `room_boundaries` is in starting_stock (already present).
   - If `floor_slabs` is missing, execute `build_floor_slabs` (costs 1 work unit).

2. **Generate Wall Solids**:
   - Confirm `wall_network` is in starting_stock (already present).
   - If `wall_solids` is missing, execute `extrude_walls` (costs 1 work unit).

3. **Apply Door Openings**:
   - Confirm `door_positions` is in starting_stock (already present).
   - If `walls_with_openings` is missing, execute `cut_openings` (costs 1 work unit).

4. **Final Validation**:
   - Use `inspect` to confirm presence of `floor_slabs` and `walls_with_openings` in inventory.
   - If both are confirmed, execute `publish` to complete the work order.

## Cautions
- **Avoid Redundant Processing**: Do not re-run `build_wall_footprints` or `trace_rooms` if `wall_network` and `room_boundaries` are already present.
- **Order Dependency**: `extrude_walls` must precede `cut_openings` to ensure wall solids are available for modification.
- **Inventory Integrity**: Confirm `door_positions` align with model coordinates before cutting openings; misalignment may require `resolve_door_positions` (not in action_space).

Current observations and environment feedback always override this skill.