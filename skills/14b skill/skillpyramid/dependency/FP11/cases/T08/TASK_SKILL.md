# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs (`floor_slabs`) for all enclosed rooms in a construction plan, ensuring all prerequisites are met and required outputs are validated before publication.

## Possible Strategies
1. Assemble source sheets into a unified plan if not already provided
2. Process wall axes to form a connected wall network
3. Identify room boundaries through tracing
4. Generate floor slabs using room definitions
5. Validate all required outputs before publication

## Retrieved Lessons
- **dependency-fp11-r20** confirms the critical sequence: `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` for successful floor slab delivery.
- **floor-plan-model-assembly-workflow** emphasizes the need to calibrate and stitch source sheets into an `assembled_plan` before processing wall geometry.
- **dependency-fp11-r01** highlights that `trace_rooms` is mandatory to generate `room_boundaries`, which are explicitly required for `build_floor_slabs`.

## Execution Checklist
1. **Verify starting_stock**: Confirm `source_sheets` are available (provided in task context).
2. **Assemble plan if needed**: 
   - Use `stitch_sheets` to combine fragments into `assembled_plan` if required (not explicitly provided in starting_stock).
3. **Extract wall geometry**:
   - Run `extract_wall_axes` to generate `wall_axes` from the plan.
4. **Process wall intersections**:
   - Execute `split_intersections` to create `split_axes`.
   - Use `weld_endpoints` to form `wall_network` from `split_axes`.
5. **Identify room boundaries**:
   - Run `trace_rooms` to generate `room_boundaries` from `wall_network`.
6. **Generate floor slabs**:
   - Execute `build_floor_slabs` using `room_boundaries` as input.
7. **Validate inventory**:
   - Use `inspect` to confirm `floor_slabs` is in the confirmed inventory.
8. **Publish deliverable**:
   - Execute `publish` only when `floor_slabs` is confirmed in inventory.

## Cautions
- **Do not skip** `split_intersections` or `weld_endpoints` - these steps are required to form `wall_network` for room tracing.
- **Verify** `room_boundaries` exist before executing `build_floor_slabs` (observed failure in trajectory R07 without this step).
- **Avoid** executing `resolve_door_positions` or `cut_openings` - these operations are unrelated to floor slab delivery and void the candidate.
- **Do not repeat** completed processing steps (e.g., re-running `stitch_sheets` if `assembled_plan` is already confirmed).
- **Confirm** all required work units are available before executing `build_floor_slabs` (12 work units allocated in task context).

Current observations and environment feedback always override this skill.