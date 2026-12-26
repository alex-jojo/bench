# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using room boundaries and wall network data from the supplied drawing.

## Possible Strategies
1. Extract room boundaries from the plan using `trace_rooms`.
2. Use the existing `wall_network` to build floor slabs for each room via `build_floor_slabs`.
3. Verify all required outputs are confirmed before publishing.

## Retrieved Lessons
- **dependency-fp01-r02**: Requires `room_boundaries` and `wall_network` for `build_floor_slabs`.
- **building-floor-plan-model**: Sequential tool application with artifact reuse.

## Execution Checklist
1. **Check inventory**: Confirm `wall_network` is available (already in starting stock).
2. **Extract room boundaries**: If `room_boundaries` are not present, execute `trace_rooms` to generate them.
3. **Build floor slabs**: Run `build_floor_slabs` using `room_boundaries` and `wall_network`.
4. **Publish**: Only when `floor_slabs` is confirmed in the inventory and all required artifacts are present.

## Cautions
- Ensure `room_boundaries` are available before invoking `build_floor_slabs`.
- Avoid reusing completed tools (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) as they are already processed.
- Monitor work units and calls to stay within resource limits.
- If `room_boundaries` are missing, prioritize `trace_rooms` over alternative methods (e.g., deriving from `assembled_plan`).

Current observations and environment feedback always override this skill.