# Complete Floor and Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the floor and wall model by adding missing components (floor slabs, walls with openings) and validating all required outputs for publication.

## Possible Strategies
1. Reuse existing assembled_plan and door_positions as foundational elements.
2. Execute missing processing steps: build_floor_slabs, extrude_walls, and cut_openings.
3. Validate all required outputs (floor_slabs, walls_with_openings, assembled_plan) before publication.

## Retrieved Lessons
- **dependency-fp11-r02**: Floor slabs (`build_floor_slabs`) are critical for the deliverable; missing steps void the order.
- **floor-plan-construction-pattern-workflow**: Sequential processing (calibration → axis processing → wall construction → validation) ensures completeness.
- **dependency-fp11-r19**: Missing steps (build_floor_slabs, extrude_walls) directly cause publication rejection.

## Execution Checklist
1. **Confirm missing outputs**: Check inventory for `floor_slabs` and `wall_solids`. If missing, proceed with `build_floor_slabs` and `extrude_walls`.
2. **Build floor slabs**: Use `build_floor_slabs` to generate `floor_slabs` from room boundaries (`room_boundaries`).
3. **Extrude walls**: Use `extrude_walls` to create `wall_solids` from `wall_footprints`.
4. **Apply door positions**: Use `resolve_door_positions` to locate openings, then `cut_openings` to create `walls_with_openings`.
5. **Validate inventory**: Ensure `floor_slabs`, `walls_with_openings`, and `assembled_plan` are present in the inventory.
6. **Publish**: Execute `publish` only after all required artifacts are confirmed.

## Cautions
- **No redundant processing**: Avoid repeating `build_floor_slabs` or `extrude_walls` as they are single-use.
- **Inventory verification**: Publish only after confirming all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are in the inventory.
- **Order dependency**: `cut_openings` requires `wall_solids` from `extrude_walls`; ensure these are completed before applying door positions.
- **Resource constraints**: Use remaining work units efficiently; missing steps will void the order.

Current observations and environment feedback always override this skill.