# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model (complete_model) containing room floors and walls with all scheduled door openings from source sheets.

## Possible Strategies
Coordinate interdependent operations: calibrate drawing fragments, construct floor slabs, resolve door positions before cutting openings, and verify all required outputs before submission.

## Retrieved Lessons
- **dependency-fp07-r16** confirms floor slabs must be built after room boundaries are traced, and door positions must be resolved before cutting openings.
- **model-assembly-coordination** emphasizes inventory verification and the sequence: axes processing → wall network → room tracing → component generation.
- **dependency-fp07-r14** explicitly requires resolving door positions before cutting openings to ensure accurate placement.
- **model-assembly-workflow** outlines the full sequence: wall axes processing → wall network → room boundaries → floor slabs → door positions → wall openings.

## Execution Checklist
1. **Verify source_sheets availability** and calibrate fragments using `stitch_sheets` and `calibrate_mosaic` if needed.
2. **Process wall axes**: Use `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create a connected wall network.
3. **Trace room boundaries** using `trace_rooms` to define spatial enclosures.
4. **Build floor slabs** using `build_floor_slabs` based on room boundaries.
5. **Resolve door positions** with `resolve_door_positions` to map openings to model coordinates.
6. **Cut openings** in wall solids using `cut_openings` (requires pre-existing `wall_solids` from starting_stock).
7. **Verify inventory** contains `floor_slabs`, `walls_with_openings`, and `metric_mosaic` before executing `publish`.

## Cautions
- Avoid repeating completed operations (e.g., re-running `extrude_walls` if `wall_solids` already exist).
- Ensure `resolve_door_positions` is executed before `cut_openings` to prevent misaligned openings.
- Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) are explicitly listed in available_outputs before submission.
- Respect single-use processing constraints to prevent order voiding.

Current observations and environment feedback always override this skill.