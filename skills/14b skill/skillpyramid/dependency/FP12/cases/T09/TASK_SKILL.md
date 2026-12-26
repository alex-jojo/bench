# Complete Model Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-modeling task to deliver `complete_model` with `floor_slabs` and `walls_with_openings` validated against `assembled_plan`

## Possible Strategies
1. Use `trace_rooms` to derive room boundaries for floor slabs
2. Generate wall structures via `build_wall_footprints` → `extrude_walls`
3. Position doors with `resolve_door_positions` before cutting openings
4. Confirm all required artifacts before final publication

## Retrieved Lessons
- From *complete-model-assembly-workflow*: Core workflow for synchronizing floors/walls with assembled plans
- From *dependency-fp12-r19/r20*: Validated sequence for door-opening integration
- From *dependency-fp12-r18/r13*: Confirmed wall assembly pattern with openings

## Execution Checklist
1. **Verify assembled_plan** is present in starting_stock (confirmed)
2. **Trace rooms** if room_boundaries missing (required for floor_slabs)
3. **Build floor slabs** using room_boundaries
4. **Build wall footprints** if wall_network missing
5. **Extrude walls** to create wall_solids
6. **Resolve door positions** using wall_network
7. **Cut openings** to produce walls_with_openings
8. **Publish** only when floor_slabs, walls_with_openings, and assembled_plan are all confirmed

## Cautions
- Avoid recalibrating sheets if assembled_plan already exists
- Ensure door_positions precede cut_openings
- Verify work_units sufficient for all required operations
- Do not repeat operations listed in episode_completed_operations
- Confirm starting_stock contains assembled_plan before skipping calibration steps

Current observations and environment feedback always override this skill.