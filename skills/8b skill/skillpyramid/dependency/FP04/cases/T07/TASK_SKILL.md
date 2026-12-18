# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls, resolving door positions, and cutting openings in sequence to meet the target deliverable.

## Possible Strategies
1. Extrude wall footprints into full-height wall solids using extrude_walls
2. Resolve door positions from scheduled openings using resolve_door_positions
3. Cut openings in wall solids using resolved door positions with cut_openings

## Retrieved Lessons
- **resolve-door-positions-cut-openings-workflow**: Requires sequential execution of extrude_walls → resolve_door_positions → cut_openings
- **Inputs**: wall_footprints (from build_wall_footprints), assembled_plan (from stitch_sheets), metric_mosaic (from calibrate_mosaic)
- **Outputs**: walls_with_openings (from cut_openings)

## Execution Checklist
- [ ] Confirm wall_footprints is in available_outputs (required for extrude_walls)
- [ ] Execute extrude_walls to produce wall_solids
- [ ] Verify wall_solids is in available_outputs
- [ ] Confirm assembled_plan is in available_outputs (required for resolve_door_positions)
- [ ] Run resolve_door_positions to generate door_positions
- [ ] Check door_positions is in available_outputs
- [ ] Apply cut_openings to wall_solids using door_positions
- [ ] Validate walls_with_openings is in available_outputs
- [ ] Use publish to submit deliverable when all requirements are met

## Cautions
- Cannot extrude_walls without wall_footprints
- Must resolve door positions before cutting openings
- Requires assembled_plan for accurate door positioning
- Missing wall_solids or door_positions voids the candidate
- Ensure all prerequisites are in available_outputs before proceeding

Current observations and environment feedback always override this skill.