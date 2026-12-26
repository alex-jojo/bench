# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for enclosed rooms using an assembled plan and calibrated metric fragments.

## Possible Strategies
1. Confirm assembled_plan contains complete room definitions
2. Trace room boundaries from plan using trace_rooms
3. Build floor slabs for each identified room using build_floor_slabs

## Retrieved Lessons
- **process-structural-axes**: Calibrating fragments and assembling plans is foundational for structural operations. This includes calibrating east/west metrics, stitching sheets, and processing wall axes.
- **dependency-fp09-r06**: Structural base preparation requires assembled plans and metric calibration. Room boundary tracing is critical before slab generation.
- **dependency-fp09-r20**: Room slab generation depends on accurate plan assembly and boundary identification through wall network processing.

## Execution Checklist
1. **Inspect** available_outputs to confirm assembled_plan and metric calibration (east_metric/west_metric) are present
2. If room_boundaries not in inventory, execute **trace_rooms** to identify enclosed spaces
3. Execute **build_floor_slabs** using confirmed room boundaries
4. **Publish** when floor_slabs is confirmed in inventory

## Cautions
- Ensure assembled_plan is fully calibrated before tracing rooms
- Avoid redundant processing of already-completed floor slabs
- Verify room boundaries match metric calibration from east/west sheets
- Do not attempt to publish before floor_slabs is explicitly generated
- Repeating structural base preparation steps after this operation voids the candidate

Current observations and environment feedback always override this skill.