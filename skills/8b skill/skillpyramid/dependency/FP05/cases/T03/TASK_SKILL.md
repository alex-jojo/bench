# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using existing wall network data and room boundaries.

## Possible Strategies
1. Trace room boundaries from the existing wall network
2. Build floor slabs using the traced room boundaries
3. Verify all required outputs are present before submission

## Retrieved Lessons
- **dependency-fp05-r12**: Requires room boundaries and wall footprints for floor slabs, but wall network may substitute for footprints
- **dependency-fp05-r03**: Explicitly confirms build_floor_slabs is required for deliverable completion
- **dependency-fp05-r18**: Valid sequence: weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs (but weld_endpoints is already completed in starting stock)
- **dependency-fp05-r02**: Emphasizes stitching sheets and axis processing as prerequisites, but these are already fulfilled in starting stock

## Execution Checklist
1. **Check Inventory**: Confirm 'wall_network' is present (already in starting stock)
2. **Trace Rooms**: Execute `trace_rooms` to generate 'room_boundaries' if not present
3. **Build Floor Slabs**: Execute `build_floor_slabs` after confirming 'room_boundaries' exists
4. **Verify Completion**: Use `inspect` to confirm 'floor_slabs' is in available_outputs
5. **Submit Deliverable**: Use `publish` when all requirements are met

## Cautions
- Requires 'wall_network' in starting stock (already provided)
- Must trace rooms before building slabs (critical dependency)
- Ensure no resource exhaustion (12 work units available)
- Do not skip `trace_rooms` if 'room_boundaries' is missing
- Verify all outputs are present before submission

Current observations and environment feedback always override this skill.