# Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete an architectural model by sequentially processing calibration, wall extrusion, opening cuts, floor slabs, and final publication using available fragments and structural definitions.

## Possible Strategies
1. **Verify Starting Stock**: Confirm presence of `assembled_plan`, `door_positions`, `wall_footprints`, `wall_network`, and `split_axes` from starting_stock.
2. **Extrude Walls**: Generate full-height wall solids (`wall_solids`) from existing wall footprints using `extrude_walls`.
3. **Cut Openings**: Use resolved door positions (`door_positions`) to create walls with openings (`walls_with_openings`) via `cut_openings`.
4. **Build Floor Slabs**: Construct room floors (`floor_slabs`) after all structural elements are defined.
5. **Finalize Model**: Publish the complete model once all required outputs are available.

## Retrieved Lessons
- **Extrusion Before Openings**: `extrude_walls` must precede `cut_openings` to ensure wall solids exist for openings (dependency-fp01-r08).
- **Sequential Dependencies**: Follow `assembled_plan` → `wall_solids` → `walls_with_openings` → `floor_slabs` (hierarchical-model-completion-workflow).
- **Room Boundaries**: `room_boundaries` from starting_stock validates room tracing is already complete (dependency-fp01-r10).

## Execution Checklist
- **Check Inventory**: Confirm `wall_footprints` and `door_positions` are present (starting_stock includes both).  
- **Extrude Walls**: Use `extrude_walls` to produce `wall_solids` (required for `cut_openings`).  
- **Cut Openings**: Execute `cut_openings` to generate `walls_with_openings` using existing `door_positions`.  
- **Build Floors**: Run `build_floor_slabs` to create `floor_slabs` after structural elements are finalized.  
- **Verify Outputs**: Ensure `assembled_plan`, `walls_with_openings`, `room_boundaries`, and `floor_slabs` are in inventory.  
- **Publish**: Use `publish` only when all required outputs (`complete_model`) are confirmed.

## Cautions
- **Resource Limits**: Monitor work_units (12 available) and remaining_calls (14) to avoid exceeding limits.  
- **No Repeats**: Do not re-execute completed tools (e.g., `extrude_walls` cannot be reused).  
- **Dependency Chain**: Skipping `extrude_walls` invalidates `walls_with_openings` and `complete_model`.  
- **Inventory Checks**: Always verify `available_outputs` before proceeding to avoid invalid_action_format errors.  

Current observations and environment feedback always override this skill.