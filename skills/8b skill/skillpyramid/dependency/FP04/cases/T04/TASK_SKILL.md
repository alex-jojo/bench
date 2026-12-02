# Wall Openings Sequencing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by ensuring wall_solids and door_positions are available through sequential processing.

## Possible Strategies
1. **Extrude walls** to create wall_solids from existing wall_network.
2. **Resolve door positions** using split_axes and wall_solids to locate openings.
3. **Cut openings** with resolved door positions to produce walls_with_openings.
4. **Publish** the final output once all prerequisites are met.

## Retrieved Lessons
- **Extrude walls first** (`extrude_walls`) to generate `wall_solids` (dependency-fp04-r08).
- **Resolve door positions** (`resolve_door_positions`) requires `wall_solids` and `split_axes` (dependency-fp04-r14).
- **Cut openings** (`cut_openings`) depends on `wall_solids` and `door_positions` (dependency-fp04-r16).

## Execution Checklist
- **Verify inputs**: Confirm `wall_network` (from starting stock) is available for `extrude_walls`.
- **Extrude walls**: Use `extrude_walls` to produce `wall_solids` (1 work unit).
- **Resolve door positions**: Use `resolve_door_positions` with `split_axes` (from starting stock) and `wall_solids` (new output) to generate `door_positions` (1 work unit).
- **Cut openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings` (1 work unit).
- **Publish**: Use `publish` when `walls_with_openings` is confirmed (0 work units).

## Cautions
- **Work unit limit**: Total of 3 work units required (12 available).
- **Input dependency**: Ensure `wall_network` and `split_axes` are in starting stock.
- **No repeats**: Avoid reusing completed operations like `extrude_walls` after `wall_solids` is generated.
- **Order criticality**: `extrude_walls` → `resolve_door_positions` → `cut_openings` is mandatory.

Current observations and environment feedback always override this skill.