# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using room boundaries and publish the deliverable.

## Possible Strategies
1. **Trace rooms** to identify boundaries.
2. **Build floor slabs** using the derived room boundaries.
3. **Publish** the final deliverable once all required outputs are confirmed.

## Retrieved Lessons
- **trace_rooms** (produces `room_boundaries`) is essential for defining room boundaries.
- **build_floor_slabs** (produces `floor_slabs`) is the primary tool for generating the deliverable.
- **publish** is required to finalize the deliverable once all artifacts are confirmed.

## Execution Checklist
1. **Inspect** the current inventory to check if `room_boundaries` are available.
   - If `room_boundaries` are not present, execute `trace_rooms` to generate them.
2. **Build floor slabs** using the confirmed `room_boundaries`.
3. **Publish** the deliverable once `floor_slabs` are confirmed in the inventory.

## Cautions
- Ensure `room_boundaries` are available before initiating `build_floor_slabs`.
- Monitor work units to avoid exceeding the available resource limit.
- Do not repeat completed operations (e.g., `trace_rooms` after `room_boundaries` are already present).
- If `publish` fails, recheck the inventory for all required outputs (`floor_slabs`).

Current observations and environment feedback always override this skill.