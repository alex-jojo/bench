# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates by leveraging calibrated drawing fragments and wall network processing.

## Possible Strategies
1. Extract wall axes from calibrated fragments (east_metric, west_metric) to establish spatial reference.
2. Generate wall solids from extracted axes to identify openings.
3. Use scheduled openings to determine door positions in model coordinates.

## Retrieved Lessons
- Use wall axes extraction and wall solid generation as foundational steps.
- Leverage existing calibrated fragments (east_metric, west_metric) for alignment.
- Ensure wall openings are properly identified before door positioning.

## Execution Checklist
1. **Extract Wall Axes**: Call `extract_wall_axes` to obtain wall axes from calibrated fragments.
2. **Generate Wall Solids**: Use `extrude_walls` to create full-height wall solids from extracted axes.
3. **Identify Openings**: Execute `cut_openings` to create walls_with_openings based on scheduled openings.
4. **Resolve Door Positions**: Call `resolve_door_positions` to locate doors in model coordinates using wall axes and openings.

## Cautions
- Missing wall axes or solids will prevent door position resolution; verify all prerequisite steps are completed.
- Ensure `resolve_door_positions` is called only after walls_with_openings are confirmed in the inventory.
- Do not reprocess completed steps (e.g., `extrude_walls`) as it voids the candidate.

Current observations and environment feedback always override this skill.