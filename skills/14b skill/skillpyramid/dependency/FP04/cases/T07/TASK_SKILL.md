# Wall Model Assembly with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-assembly task to deliver walls_with_openings by cutting scheduled openings in wall solids derived from an assembled plan.

## Possible Strategies
Follow the proven sequence from dependency-fp04-r20: 
1. Build wall footprints from the assembled plan
2. Extrude walls to create full-height solids
3. Resolve door positions using model coordinates
4. Cut openings in the wall solids

## Retrieved Lessons
- **dependency-fp04-r20** confirms the critical sequence: `extrude_walls → resolve_door_positions → cut_openings` when wall_solids are available
- **complete-model-assembly-workflow** establishes that wall_solids require prior wall footprint construction
- **dependency-fp04-r05** confirms that `cut_openings` requires `wall_solids` as a prerequisite

## Execution Checklist
1. **Verify starting_stock** contains `assembled_plan` (confirmed)
2. **Build wall footprints** using `build_wall_footprints` (creates `wall_footprints`)
3. **Generate wall solids** with `extrude_walls` (produces `wall_solids`)
4. **Resolve door positions** via `resolve_door_positions` (creates `door_positions`)
5. **Cut openings** using `cut_openings` (produces `walls_with_openings`)
6. **Publish** when `walls_with_openings` is confirmed in inventory

## Cautions
- Do not repeat completed operations (single-use constraint)
- Ensure `wall_solids` are fully generated before cutting openings
- Use only current action_space commands (no calibration or stitching steps needed)
- If `build_wall_footprints` fails, investigate whether `assembled_plan` contains pre-existing wall footprint data

Current observations and environment feedback always override this skill.