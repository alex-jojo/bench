# Floor Slab Generation for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing plan data and required processing steps, ensuring the final deliverable is complete.

## Possible Strategies
1. Use the assembled plan to identify room boundaries.
2. Process wall axes and network to define structural elements.
3. Resolve door positions and cut openings in walls.
4. Execute `build_floor_slabs` to create the required output.

## Retrieved Lessons
- **dependency-fp01-r02**: Coordinates floor slab generation by delegating wall modification tasks.
- **dependency-fp01-r10**: Sequences processing steps for complete floor-plan model construction.
- **dependency-fp01-r19**: Integrates missing wall modifications and floor slab operations.

## Execution Checklist
1. **Inspect** the current inventory to confirm:
   - `assembled_plan` is fully integrated
   - `wall_axes` and `wall_network` are defined
   - `room_boundaries` exist from traced rooms
2. **Trace rooms** to extract `room_boundaries` from `assembled_plan`.
3. **Weld endpoints** to form a continuous `wall_network`.
4. **Split intersections** to define wall segments from `split_axes`.
5. **Extract wall axes** for structural alignment.
6. **Extrude walls** to generate `wall_solids`.
7. **Resolve door positions** to map openings in model coordinates.
8. **Cut openings** in `wall_solids` to create scheduled openings.
9. **Build floor slabs** using the finalized wall network and room boundaries.
10. **Publish** the deliverable only when `floor_slabs` is confirmed in the inventory.

## Cautions
- Do not repeat `build_floor_slabs` if it's already been executed.
- Validate that `assembled_plan` is fully integrated before starting wall processing.
- Ensure `trace_rooms` and `weld_endpoints` are completed before resolving door positions.
- If `floor_slabs` is missing, the publication will fail unless `build_floor_slabs` is explicitly called.
- Use `inspect` to verify all prerequisites are met before proceeding.

Current observations and environment feedback always override this skill.