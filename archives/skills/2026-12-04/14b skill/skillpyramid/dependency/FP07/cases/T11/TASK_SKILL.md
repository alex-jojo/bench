# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural-modeling task to deliver floor slabs for enclosed rooms using a pre-assembled plan

## Possible Strategies
1. Confirm room boundaries via trace_rooms (required input for build_floor_slabs)
2. Execute build_floor_slabs using room_boundaries
3. Verify floor_slabs output is complete
4. Submit via publish when all requirements are met

## Retrieved Lessons
- **dependency-fp07-r13**: Confirmed that weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs is a valid sequence when wall structure data is pre-processed
- **dependency-fp07-r08**: Established that trace_rooms must be executed before build_floor_slabs to generate required room_boundaries
- **dependency-fp07-r18**: Confirmed that trace_rooms is necessary when starting from wall_axes and wall_footprints

## Execution Checklist
1. [Inspect inventory] Check if room_boundaries is already present in available_outputs
2. If missing, execute `trace_rooms` to generate room boundaries
3. Execute `build_floor_slabs` using room_boundaries as input
4. Verify floor_slabs appears in confirmed inventory
5. Use `publish` only when floor_slabs is complete and all required outputs are accounted for

## Cautions
- Must not repeat operations already present in starting_stock (e.g., stitch_sheets is redundant as assembled_plan is pre-supplied)
- Requires careful verification of room_boundaries existence before slab generation
- Limited work_units (12) necessitate efficient operation sequencing (avoid unnecessary steps like extrude_walls or cut_openings)
- Submission requires all artifacts for the deliverable - focus on floor_slabs as the sole required output

Current observations and environment feedback always override this skill.