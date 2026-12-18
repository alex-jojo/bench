# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using an assembled plan, ensuring wall network completeness and room boundary definition.

## Possible Strategies
1. Verify assembled_plan contains complete room boundaries
2. Confirm wall network is fully formed with all intersections resolved
3. Execute floor slab construction for every enclosed room using wall extrusion as foundation

## Retrieved Lessons
- **dependency-fp10-r06**: Requires wall_network completion before floor slab construction
- **dependency-fp10-r11**: Integrates wall preparation (extrude_and_cut) and room tracing
- **dependency-fp10-r03**: Uses split_intersections and weld_endpoints for wall network formation
- **dependency-fp10-r15**: Mandates trace_rooms and extrude_and_cut before floor slab creation
- **dependency-fp10-r04**: Ensures floor_slabs are built before publication

## Execution Checklist
- **Confirm assembled_plan exists**: Use `inspect` to verify "assembled_plan" in available_outputs
- **Check for wall_network**: If missing, execute:
  - `split_intersections` (produces split_axes)
  - `weld_endpoints` (produces wall_network)
- **Trace room boundaries**: Execute `trace_rooms` to generate room_boundaries
- **Prepare walls**: [reuse skill: extrude_and_cut | when: wall_footprints and door_positions are available | provides: walls_with_openings]
- **Build floor slabs**: Execute `build_floor_slabs` using room_boundaries as input
- **Verify outputs**: Confirm "floor_slabs" appears in available_outputs
- **Submit deliverable**: Use `publish` when all required outputs are validated

## Cautions
- Requires assembled_plan in inventory; cannot proceed without it
- Wall network must be complete (split_intersections/weld_endpoints) before tracing rooms
- Cannot repeat processing steps once completed
- Floor_slabs must be present in available_outputs before publication
- Failure to complete wall preparation or room tracing will void the candidate
- Resource constraints (work_units) may limit parallel operations