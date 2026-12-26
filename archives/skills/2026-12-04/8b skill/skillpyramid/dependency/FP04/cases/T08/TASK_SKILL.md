# Generate Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms by tracing room boundaries and constructing slabs using architectural drawings.

## Possible Strategies
1. Assemble fragmented drawings into a unified plan using `stitch_sheets` and `calibrate_mosaic` if needed.
2. Trace room boundaries using `trace_rooms` to identify enclosed spaces.
3. Build floor slabs using `build_floor_slabs` with room boundaries as spatial references.
4. Validate inventory completeness before final submission.

## Retrieved Lessons
- **dependency-fp04-r15**: `build_floor_slabs` must follow `trace_rooms` to ensure room boundaries guide slab construction.
- **dependency-fp04-r07**: `floor_slabs` is a required output that cannot be derived from other tools; it must be explicitly generated.
- **dependency-fp04-r12**: Floor slabs are a mandatory precondition for publication, requiring sequential processing of wall and room data.

## Execution Checklist
1. **Check Starting Stock**: Confirm `source_sheets` is available (already in starting_stock).  
2. **Assemble Plan** (if needed): Use `stitch_sheets` to combine fragments into `assembled_plan` if `room_boundaries` are not directly available.  
3. **Trace Rooms**: Execute `trace_rooms` to produce `room_boundaries` (required input for `build_floor_slabs`).  
4. **Validate Boundaries**: Use `inspect` to confirm `room_boundaries` exists in `available_outputs`.  
5. **Build Floor Slabs**: Invoke `build_floor_slabs` with `room_boundaries` as input.  
6. **Check Resources**: Ensure sufficient work units (minimum 12 required; 12 available).  
7. **Final Submission**: Use `publish` only if `floor_slabs` is in inventory and all required outputs are confirmed.  

## Cautions
- **Missing Boundaries**: If `room_boundaries` are absent, the `build_floor_slabs` step will fail. Revert to `trace_rooms` or ensure prior steps complete.  
- **Work Unit Limits**: Do not attempt `build_floor_slabs` if work units drop below 1 (12 available initially).  
- **Redundant Steps**: Avoid repeating `trace_rooms` or `build_floor_slabs` after successful execution.  
- **Inventory Validation**: Always use `inspect` before `publish` to confirm `floor_slabs` is present.  

Current observations and environment feedback always override this skill.