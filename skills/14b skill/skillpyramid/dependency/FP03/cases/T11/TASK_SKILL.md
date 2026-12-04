# Room Floor Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for enclosed rooms by tracing room boundaries from the assembled plan and generating slabs using those boundaries.

## Possible Strategies
1. Confirm room boundaries via trace_rooms on assembled_plan
2. Execute build_floor_slabs using room boundaries
3. Verify floor_slabs in inventory
4. Submit via publish when requirements met

## Retrieved Lessons
- **dependency-fp03-r20** confirms the core workflow pattern for delivering floor slabs when assembled_plan and calibration data are available
- **calibrate-stitch-process-axes-trace-build** validates the sequence of tracing rooms before slab generation
- **dependency-fp03-r10** emphasizes the dependency of floor slabs on room boundaries derived from the assembled plan

## Execution Checklist
1. [Check] Confirm assembled_plan is in starting_stock (already present)
2. [Action] Execute trace_rooms to generate room_boundaries (if not already present)
3. [Action] Execute build_floor_slabs using room_boundaries as input
4. [Check] Verify floor_slabs appears in available_outputs
5. [Action] Use publish when floor_slabs is confirmed in inventory

## Cautions
- Avoid re-running trace_rooms if room_boundaries already exist in inventory
- Ensure work_units ≥ 1 before committing to build_floor_slabs
- Do not attempt to publish before confirming floor_slabs is in inventory
- Cannot reuse operations already marked as completed in episode_completed_operations

Current observations and environment feedback always override this skill.