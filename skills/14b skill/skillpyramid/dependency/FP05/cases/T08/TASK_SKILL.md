# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver structurally accurate floor slabs (`floor_slabs`) for enclosed rooms by assembling drawing fragments, constructing a wall network, tracing room boundaries, and validating prerequisites before final publication.

## Possible Strategies
1. Calibrate drawing fragments and assemble them into a common frame
2. Extract wall axes and construct a connected wall network
3. Trace room boundaries using the validated wall network
4. Generate floor slabs based on room boundaries
5. Export deliverable via publication tool

## Retrieved Lessons
- **dependency-fp05-r13**: Wall network reuse for slab construction requires explicit validation of `wall_network` before room boundary tracing
- **dependency-fp05-r07**: Room boundary identification depends on assembled plan (`assembled_plan`) and extracted wall axes (`wall_axes`)
- **dependency-fp05-r03**: Floor slabs must be explicitly generated before attempting publication

## Execution Checklist
1. **Calibrate drawing fragments**:
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric` from source_sheets
   - Use `stitch_sheets` with `east_metric` and `west_metric` to create `assembled_plan`

2. **Extract wall axes**:
   - Run `extract_wall_axes` on `assembled_plan` to produce `wall_axes`

3. **Construct wall network**:
   - Use `split_intersections` on `wall_axes` to create `split_axes`
   - Use `weld_endpoints` on `split_axes` to generate `wall_network`

4. **Trace room boundaries**:
   - Run `trace_rooms` with `assembled_plan` and `wall_network` to produce `room_boundaries`

5. **Generate floor slabs**:
   - Use `build_floor_slabs` with `room_boundaries` to create `floor_slabs`

6. **Final validation**:
   - Confirm `floor_slabs` is in available_outputs
   - Ensure no prior operations were repeated (check episode_completed_operations)

7. **Publish deliverable**:
   - Use `publish` tool only when `floor_slabs` is confirmed in inventory

## Cautions
- Never repeat completed operations (e.g., re-running `calibrate_east_sheet` if `east_metric` already exists)
- Ensure `wall_network` is fully validated before tracing rooms
- Verify `room_boundaries` matches required output format before slab generation
- Publication fails if `floor_slabs` is missing, even if walls are complete
- Avoid assuming `assembled_plan` contains room geometry; explicitly trace boundaries

Current observations and environment feedback always override this skill.