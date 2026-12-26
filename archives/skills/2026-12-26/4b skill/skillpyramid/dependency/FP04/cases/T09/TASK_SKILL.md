# Architectural Model Completion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model by sequentially applying calibration, structural formation, and door integration steps, ensuring all required outputs are confirmed before publication.

## Possible Strategies
1. **Foundation Setup**: Begin with floor slabs and wall footprints to establish the base structure.
2. **Fragment Alignment**: Calibrate east and west fragments to ensure coordinate consistency.
3. **Wall Construction**: Extrude walls and resolve door positions to define openings.
4. **Final Integration**: Cut openings, verify wall networks, and publish the complete model.

## Retrieved Lessons
- **Sequential Tool Application**: Follow the order of `build_floor_slabs → build_wall_footprints → calibrate_east_sheet → calibrate_west_sheet → extrude_walls → trace_rooms → resolve_door_positions → cut_openings`.
- **Fragment Alignment**: Use `stitch_sheets` if fragments are misaligned, but skip if `assembled_plan` is already available in starting stock.
- **Door Integration**: Resolve door positions before cutting walls to ensure spatial accuracy.

## Execution Checklist
1. **Confirm Starting Stock**: Verify `assembled_plan` and `source_sheets` are available.
2. **Build Floor Slabs**: Use `build_floor_slabs` to generate `floor_slabs`.
3. **Construct Wall Footprints**: Apply `build_wall_footprints` to create `wall_footprints`.
4. **Calibrate Fragments**: 
   - Run `calibrate_east_sheet` (produces `east_metric`).
   - Run `calibrate_west_sheet` (produces `west_metric`).
5. **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids`.
6. **Trace Rooms**: Use `trace_rooms` to identify `room_boundaries`.
7. **Resolve Door Positions**: Apply `resolve_door_positions` to locate `door_positions`.
8. **Cut Openings**: Run `cut_openings` to modify `wall_solids` into `walls_with_openings`.
9. **Verify Outputs**: Confirm `floor_slabs`, `wall_solids`, `door_positions`, and `assembled_plan` are in `available_outputs`.
10. **Publish**: Use `publish` only when all required artifacts are confirmed.

## Cautions
- **Order Dependencies**: Do not skip `extrude_walls` before `resolve_door_positions` or `cut_openings`.
- **Avoid Redundancy**: Skip calibration steps if `assembled_plan` is already in starting stock.
- **Publication Threshold**: Ensure all deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in `available_outputs` before publishing.
- **Work Unit Management**: Monitor remaining work units (12) to avoid exceeding limits during processing.

Current observations and environment feedback always override this skill.