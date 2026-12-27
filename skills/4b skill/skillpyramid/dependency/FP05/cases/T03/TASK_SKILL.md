# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the wall network and room boundaries derived from the supplied drawing.

## Possible Strategies
1. **Trace Room Boundaries**: Use the existing wall network to identify enclosed rooms and their boundaries.
2. **Build Floor Slabs**: Generate floor slabs based on the traced room boundaries.
3. **Publish**: Confirm the deliverable is complete and submit it.

## Retrieved Lessons
- **model-construction-pipeline**: Sequential calibration and assembly steps ensure spatial accuracy.
- **dependency-fp05-r02**: Room-based processing requires tracing boundaries and using wall network data.
- **dependency-fp05-r12**: Split axes and wall network are critical for defining room boundaries.

## Execution Checklist
1. **Check for Room Boundaries**: If `room_boundaries` are not present in the inventory, run `trace_rooms` to generate them.
2. **Build Floor Slabs**: Use `build_floor_slabs` to create floor slabs for each traced room.
3. **Confirm Inventory**: Ensure `floor_slabs` is in the confirmed inventory.
4. **Publish**: Use `publish` to submit the deliverable once all artifacts are confirmed.

## Cautions
- Ensure no prior floor slab processing has occurred to avoid voiding the candidate.
- Verify room boundaries are accurately traced before generating slabs.
- If `room_boundaries` are already present, skip `trace_rooms` to save resources.
- Always confirm `floor_slabs` is in the inventory before submitting.

Current observations and environment feedback always override this skill.