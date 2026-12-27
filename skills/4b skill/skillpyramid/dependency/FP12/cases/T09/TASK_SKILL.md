# Complete Floor-Wall Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete architectural model with accurate door placements, unified wall networks, and spatially coordinated elements.

## Possible Strategies
1. Resolve door positions using wall axes, room boundaries, and wall networks.
2. Build floor slabs and extrude walls based on resolved door positions and room boundaries.
3. Cut openings in walls using resolved door positions.
4. Calibrate the assembled drawing for final validation.
5. Publish the complete model when all required outputs are confirmed.

## Retrieved Lessons
- **resolve-door-positions**: Locate scheduled openings in model coordinates when wall axes, room boundaries, and wall networks are available.
- **build_floor_slabs**: Generate floor slabs using room boundaries and door positions.
- **extrude_walls**: Create full-height wall solids from wall footprints.
- **calibrate_mosaic**: Align fragments for final drawing calibration.

## Execution Checklist
1. **Inspect inventory** for `door_positions`. If missing:
   - [reuse skill: resolve-door-positions | when: wall_axes, room_boundaries, wall_network available | provides: door_positions]
2. **Build floor slabs** using `wall_network` and `room_boundaries` from prior steps.
3. **Extrude walls** from `wall_footprints` to create `wall_solids`.
4. **Cut openings** in `wall_solids` using `door_positions`.
5. **Calibrate the assembled drawing** with `calibrate_mosaic` to ensure alignment.
6. **Publish** the complete model only when all outputs (`floor_slabs`, `wall_solids`, `door_positions`, `metric_mosaic`) are confirmed in `available_outputs`.

## Cautions
- Avoid repeating already completed processing steps (e.g., `weld_endpoints` or `trace_rooms`).
- Ensure `door_positions` are resolved before cutting wall openings.
- Monitor work_units to stay within the 12-unit limit.
- Do not skip `resolve-door-positions` if it is a required input for subsequent steps.
- Use `inspect` to verify inventory state before each critical operation.

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: resolve-door-positions | when: the workflow needs resolve-door-positions | provides: **Skill Output**]