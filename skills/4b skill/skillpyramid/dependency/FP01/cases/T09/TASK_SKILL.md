# Complete Floor-Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with room floors and walls, incorporating all scheduled door openings through coordinated processing steps.

## Possible Strategies
1. **Build floor slabs** using `build_floor_slabs` to generate room floors.
2. **Extrude walls** with `extrude_walls` to create full-height wall solids.
3. **Resolve door positions** via `resolve_door_positions` to map openings in model coordinates.
4. **Cut openings** using `cut_openings` to create scheduled door openings in walls.
5. **Stitch sheets** with `stitch_sheets` to combine east and west fragments into a unified plan.
6. **Publish** the final model via `publish` once all artifacts are confirmed.

## Retrieved Lessons
- **Build floor slabs** is critical for completing the model (dependency-fp01-r15).
- **Resolve door positions** and **cut openings** must occur in sequence (dependency-fp01-r05).
- **Stitch sheets** is required to integrate fragments (dependency-fp01-r12).
- **Trace rooms** and **weld endpoints** establish wall networks (dependency-fp01-r12).

## Execution Checklist
1. **Confirm starting inventory**: Ensure `east_metric`, `source_sheets`, and `wall_axes` are available.
2. **Build floor slabs**: Run `build_floor_slabs` to generate `floor_slabs`.
3. **Extrude walls**: Execute `extrude_walls` to create `wall_solids`.
4. **Resolve door positions**: Use `resolve_door_positions` to map openings.
5. **Cut openings**: Apply `cut_openings` to walls with `door_positions`.
6. **Stitch sheets**: Run `stitch_sheets` to combine fragments into `assembled_plan`.
7. **Verify artifacts**: Confirm `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in inventory.
8. **Publish**: Execute `publish` to finalize the deliverable.

## Cautions
- **Missing steps**: Omitting `build_floor_slabs` or `stitch_sheets` will void the candidate (dependency-fp01-r15).
- **Resource management**: Track `work_units` and `remaining_calls` to avoid exceeding limits.
- **Order dependency**: Resolve door positions before cutting openings (dependency-fp01-r05).
- **Single-use rule**: Do not repeat completed operations (common_instructions).
- **Inventory checks**: Always verify artifacts are present before publishing.

Current observations and environment feedback always override this skill.