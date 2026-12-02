# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using room boundaries, wall axes, and split axes from the starting stock.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` to identify enclosed spaces and their boundaries if not already available in the inventory.
2. **Extract Wall Axes**: Use `extract_wall_axes` to obtain wall axes if not already present in the starting stock.
3. **Build Floor Slabs**: Execute `build_floor_slabs` to generate floor structures based on room boundaries.

## Retrieved Lessons
- **trace_rooms**: Essential for defining room boundaries, which are required for floor slab placement.
- **extract_wall_axes**: Necessary to obtain wall axes if they are not in the starting stock.
- **build_floor_slabs**: Directly produces the target output `floor_slabs` when room boundaries and wall axes are available.

## Execution Checklist
- **Check room_boundaries**: If not in `available_outputs`, run `trace_rooms` to generate them.
- **Check wall_axes**: If not in `available_outputs`, run `extract_wall_axes` to obtain them.
- **Run build_floor_slabs**: Execute the tool to generate floor slabs once room boundaries and wall axes are confirmed.

## Cautions
- **Missing room_boundaries or wall_axes**: Prevents successful slab construction; ensure these are available before proceeding.
- **Resource constraints**: Use work units efficiently to avoid exceeding the available `work_units` (12) and `release_candidates` (1).
- **Single-use processing**: Do not repeat steps; ensure each tool is used only once and its output is confirmed in the inventory.

Current observations and environment feedback always override this skill.