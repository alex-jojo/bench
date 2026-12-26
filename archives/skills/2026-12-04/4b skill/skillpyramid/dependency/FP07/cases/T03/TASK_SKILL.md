# Sequential Assembly of Floor Slabs via Integrated Drawing Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using preprocessed wall network and axis data, leveraging existing drawing fragments and spatial relationships.

## Possible Strategies
1. **Trace Rooms**: Identify room boundaries from the existing wall network to define slab regions.
2. **Build Wall Footprints**: Use wall network and axes to create footprints for slab construction.
3. **Construct Floor Slabs**: Apply room boundaries and footprints to generate final slabs.

## Retrieved Lessons
- **wall_network**: Already available from starting_stock, provides spatial continuity.
- **wall_axes**: Available for axis alignment during footprint creation.
- **room_boundaries**: Derived from tracing rooms to define slab regions.
- **build_floor_slabs**: Direct output of the task, requires room and footprint data.

## Execution Checklist
1. **Confirm room_boundaries exist**: Use `trace_rooms` to extract room boundaries from the wall network.
2. **Build wall footprints**: Execute `build_wall_footprints` with wall_network and wall_axes as inputs.
3. **Construct floor slabs**: Run `build_floor_slabs` using room_boundaries and wall_footprints.
4. **Validate output**: Ensure `floor_slabs` is in confirmed inventory.
5. **Submit result**: Call `publish` when all artifacts are confirmed.

## Cautions
- **Single-use processing**: Do not repeat `build_floor_slabs` or other tools already executed.
- **Prerequisite order**: `trace_rooms` must precede `build_wall_footprints`, which must precede `build_floor_slabs`.
- **Spatial consistency**: All steps must maintain alignment with existing wall network and axes.
- **Resource limits**: Monitor work_units and remaining_calls to avoid exceeding constraints.

Current observations and environment feedback always override this skill.