# Floor Slab Delivery for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room by tracing room boundaries, building wall footprints, and executing the mandatory final step of floor slab creation.

## Possible Strategies
1. **Room Boundary Detection**: Use `trace_rooms` to identify room boundaries from the supplied source sheets.
2. **Wall Footprint Construction**: Generate wall footprints using `build_wall_footprints` after establishing room boundaries.
3. **Floor Slab Creation**: Execute `build_floor_slabs` with room boundaries and wall footprints as prerequisites.
4. **Final Submission**: Confirm `floor_slabs` is in inventory via `inspect`, then use `publish` to deliver the output.

## Retrieved Lessons
- **Dependency Chain**: `trace_rooms` → `build_wall_footprints` → `build_floor_slabs` (from dependency-fp07-r01).
- **Mandatory Final Step**: `build_floor_slabs` must precede `publish` or the deliverable will be rejected (from dependency-fp07-r15).
- **Single-Use Constraint**: Repeating `build_floor_slabs` or using it with missing inputs voids the candidate (from dependency-fp07-r13).

## Execution Checklist
1. **Verify Room Boundaries**: Confirm `room_boundaries` exists via `inspect`. If missing, execute `trace_rooms`.
2. **Construct Wall Footprints**: Ensure `wall_footprints` is present. If missing, run `build_wall_footprints` after `room_boundaries`.
3. **Build Floor Slabs**: Call `build_floor_slabs` only if both `room_boundaries` and `wall_footprints` are confirmed.
4. **Inspect Inventory**: Use `inspect` to verify `floor_slabs` is in the inventory.
5. **Submit Deliverable**: If `floor_slabs` is confirmed, invoke `publish` to finalize the work order.

## Cautions
- **Missing Dependencies**: Skipping `trace_rooms` or `build_wall_footprints` invalidates `build_floor_slabs` and voids the candidate.
- **Single-Use Tool**: `build_floor_slabs` cannot be reapplied if skipped or if inputs are missing.
- **Order Sensitivity**: Reordering steps (e.g., `build_floor_slabs` before `trace_rooms`) results in irreversible failure.
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding the 14 calls and 12 work units allocated.

Current observations and environment feedback always override this skill.