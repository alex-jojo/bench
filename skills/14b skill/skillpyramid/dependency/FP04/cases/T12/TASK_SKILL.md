# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Floor-Plan Model Assembly: Generate a complete model containing structurally defined rooms with floor slabs and walls with scheduled openings in correct model positions.

## Possible Strategies
1. Structural Assembly Path:
   - Use `build_floor_slabs` to create floor slabs from room boundaries
   - Use `extrude_walls` to generate full-height wall solids from existing wall footprints
   - Use `cut_openings` to integrate door openings into wall solids

2. Verification Path:
   - Confirm presence of `floor_slabs` and `walls_with_openings` in inventory
   - Use `publish` only when both required outputs are confirmed

## Retrieved Lessons
- From *floor-plan-model-assembly-schema*: Structural and functional paths must be completed sequentially, with structural elements (floors, walls) preceding functional elements (openings).
- From *dependency-fp04-r16*: `build_floor_slabs` must precede wall operations, and `resolve_door_positions` must precede `cut_openings` (though `door_positions` may already be in starting_stock).
- From *dependency-fp04-r12*: `extrude_walls` requires `wall_footprints` (already in starting_stock), and `cut_openings` requires both `wall_solids` and `door_positions`.

## Execution Checklist
1. **Inventory Check**:
   - Use `inspect` to confirm current available_outputs
   - Verify presence of `floor_slabs` and `walls_with_openings` in confirmed inventory

2. **Structural Completion**:
   - If `floor_slabs` is missing:
     - Execute `build_floor_slabs` (requires `room_boundaries` from starting_stock)
   - If `walls_with_openings` is missing:
     - Execute `extrude_walls` (requires `wall_footprints` from starting_stock) to generate `wall_solids`
     - Execute `cut_openings` (requires `wall_solids` and `door_positions` from starting_stock)

3. **Final Validation**:
   - Confirm both `floor_slabs` and `walls_with_openings` are present
   - Use `publish` to submit the complete_model

## Cautions
- Avoid reprocessing operations already listed in starting_stock (e.g., `wall_footprints`, `door_positions`)
- Ensure `cut_openings` is only executed after `extrude_walls` completes
- Verify `metric_mosaic` calibration is already satisfied (present in starting_stock)
- Maintain processing order to prevent voiding work order (no repeated operations)
- Use `inspect` before each operation to confirm prerequisites are met

Current observations and environment feedback always override this skill.