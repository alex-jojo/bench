# Floor Plan Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and required processing tools, ensuring all outputs are in the confirmed inventory.

## Possible Strategies
1. Use the assembled plan to trace room boundaries.
2. Process wall axes and intersections to define the wall network.
3. Construct floor slabs based on traced room boundaries.
4. Validate all outputs before publication.

## Retrieved Lessons
- **sequential-floor-plan-construction**: Room boundaries must be traced from the wall network before slab construction.
- **dependency-fp12-r03**: Enclosed rooms require explicit tracing of room boundaries and wall network refinement.
- **dependency-fp12-r15**: Wall network (`wall_network`) and room boundaries (`room_boundaries`) are prerequisites for `build_floor_slabs`.

## Execution Checklist
1. **Extract wall axes** to define the plan's structural framework.
2. **Split intersections** to refine wall axes into coherent segments.
3. **Weld endpoints** to form a unified wall network.
4. **Trace rooms** to identify enclosed spaces and their boundaries.
5. **Build floor slabs** using the traced room boundaries.
6. **Publish** the final output only when `floor_slabs` and all required artifacts are confirmed.

## Cautions
- Avoid repeating calibration steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) if they are already in the starting stock.
- Ensure `room_boundaries` are explicitly traced before calling `build_floor_slabs`.
- Confirm that `wall_network` is fully formed and validated before proceeding to slab construction.
- Use `inspect` to verify inventory status before publication.

Current observations and environment feedback always override this skill.