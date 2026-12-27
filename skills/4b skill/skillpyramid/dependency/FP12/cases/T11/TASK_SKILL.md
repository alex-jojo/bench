# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using spatial relationships from the assembled plan, wall networks, and room boundaries.

## Possible Strategies
1. Use `trace_rooms` to extract room boundaries from the assembled plan.
2. Use `weld_endpoints` to create a unified wall network.
3. Resolve door positions using wall axes and room boundaries.
4. Call `build_floor_slabs` to generate floor slabs based on resolved door positions and room boundaries.
5. Publish the final output after validation.

## Retrieved Lessons
- `build_floor_slabs` is the only tool that produces `floor_slabs` (dependency-fp12-r15, r16, r03).
- `trace_rooms` and `weld_endpoints` are prerequisites for `build_floor_slabs` (dependency-fp12-r15).
- `resolve-door-positions` is required to generate door positions when wall axes, room boundaries, and wall networks are available (dependency-fp12-r15, r03).
- `assembled_plan` from starting stock provides the foundational plan data (dependency-fp12-r10).

## Execution Checklist
1. **Confirm assembled_plan is available** (from starting_stock).
2. **Run trace_rooms** to extract room_boundaries.
3. **Run weld_endpoints** to create wall_network.
4. **Extract wall axes** using `extract_wall_axes`.
5. **Split intersections** using `split_intersections` to generate split_axes.
6. **Resolve door positions** using `resolve-door-positions` with wall_network, room_boundaries, and wall_axes.
7. **Call build_floor_slabs** to generate floor_slabs.
8. **Publish** to finalize the deliverable after confirming floor_slabs are in available_outputs.

## Cautions
- Ensure `trace_rooms` and `weld_endpoints` are completed before resolving door positions.
- Do not repeat `build_floor_slabs` after it has been executed (single-use processing).
- Verify `door_positions` align with wall_solids and metric_mosaic in model coordinates.
- If `assembled_plan` is missing, the skill cannot proceed (starting_stock is required).
- The `publish` tool can only be called when all required outputs (floor_slabs, door_positions) are confirmed.