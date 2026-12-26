# Floor-Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with rooms, walls, and scheduled door openings by leveraging pre-prepared plan data and executing task-specific operations.

## Possible Strategies
1. Reuse existing plan preparation outputs (assembled_plan, wall_network, room_boundaries) to avoid redundant calibration.
2. Build floor slabs using room boundaries.
3. Extrude walls from footprints to create solids.
4. Cut scheduled openings into wall solids using pre-located door positions.
5. Submit only when both floor_slabs and walls_with_openings are confirmed.

## Retrieved Lessons
- **plan-preparation-workflow**: Ensures foundational plan data (axes, boundaries, metrics) is ready for modeling.
- **dependency-fp01-r17**: Demonstrates wall construction with openings using plan data.
- **dependency-fp01-r10**: Highlights reuse of plan preparation steps to avoid redundant calibration.

## Execution Checklist
1. **Verify foundational plan data**: Confirm assembled_plan, split_axes, wall_network, and room_boundaries are in inventory (already present per starting_stock).
2. **Build floor slabs**: Execute `build_floor_slabs` if `floor_slabs` is missing.
3. **Generate wall solids**: Run `extrude_walls` using `wall_footprints` (already in starting_stock) to produce `wall_solids`.
4. **Cut wall openings**: Execute `cut_openings` using `wall_solids` and `door_positions` (both present in starting_stock) to produce `walls_with_openings`.
5. **Final verification**: Ensure `floor_slabs` and `walls_with_openings` are in inventory before calling `publish`.

## Cautions
- Do not repeat calibrations (e.g., `calibrate_east_sheet`) if outputs like `east_metric` are already in starting_stock.
- Ensure `cut_openings` is called only after `extrude_walls` to avoid invalid operations.
- Monitor remaining_calls and work_units to avoid exceeding resource limits (12 work_units available).

Current observations and environment feedback always override this skill.