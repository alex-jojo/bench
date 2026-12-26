# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model (`complete_model`) requiring synchronized floor slabs and walls with scheduled door openings, leveraging pre-existing room boundaries and assembled plans.

## Possible Strategies
1. **Verify preconditions**: Confirm `wall_footprints` and `room_boundaries` are available in starting_stock.
2. **Generate wall solids**: Use `extrude_walls` on `wall_footprints` to create `wall_solids`.
3. **Cut openings**: Use `cut_openings` with `wall_solids` and pre-existing `door_positions` to produce `walls_with_openings`.
4. **Build floors**: Use `build_floor_slabs` on `room_boundaries` to generate `floor_slabs`.
5. **Final validation**: Confirm `assembled_plan` is present in starting_stock, then use `publish` when all required outputs are confirmed.

## Retrieved Lessons
- **complete-model-assembly-workflow**: Provides synchronized assembly pattern for floors and walls with dependencies.
- **dependency-fp12-r18**: Demonstrates wall model assembly workflow with openings (build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings).
- **dependency-fp12-r07**: Confirms `resolve_door_positions` must follow wall network and room boundary construction, though `door_positions` are already present in starting_stock.

## Execution Checklist
1. **Inventory Check**: Confirm `wall_footprints` and `room_boundaries` are in starting_stock.
2. **Extrude Walls**: Execute `extrude_walls` (requires `wall_footprints`) to generate `wall_solids`.
3. **Cut Openings**: Execute `cut_openings` (requires `wall_solids` and `door_positions`) to produce `walls_with_openings`.
4. **Build Floors**: Execute `build_floor_slabs` (requires `room_boundaries`) to generate `floor_slabs`.
5. **Final Validation**: 
   - Confirm `assembled_plan` is present in starting_stock.
   - Ensure `floor_slabs`, `walls_with_openings`, and `assembled_plan` are all in confirmed inventory.
6. **Publish**: Use `publish` only when all required outputs are validated.

## Cautions
- **No Repeats**: Avoid re-running completed operations like `build_wall_footprints` or `resolve_door_positions` if outputs are already in starting_stock.
- **Ordering**: Ensure `extrude_walls` precedes `cut_openings` to maintain dependency chain.
- **Inventory Check**: Always verify `assembled_plan` is present before submission, even if other components are complete.
- **Resource Constraints**: With 12 work units and 14 remaining calls, prioritize critical operations and avoid redundant inspections.

Current observations and environment feedback always override this skill.