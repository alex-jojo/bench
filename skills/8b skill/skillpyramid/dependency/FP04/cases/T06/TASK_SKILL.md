# Deliver Door Positions from Metric Mosaic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door_positions in model coordinates using an assembled_plan and metric_mosaic as inputs, following architectural drawing processing workflows.

## Possible Strategies
1. Verify wall_solids existence via inspect
2. Extrude walls from wall footprints if needed
3. Resolve door positions from wall solids using assembled_plan
4. Publish door_positions once confirmed in inventory

## Retrieved Lessons
- resolve-door-positions-cut-openings-workflow: Requires sequential execution of wall extrusion, door resolution, and opening cuts. Door positions depend on wall_solids and assembled_plan.

## Execution Checklist
- [ ] Use `inspect` to confirm available_outputs includes wall_solids
- [ ] If wall_solids missing: 
  - Execute `extrude_walls` using wall_footprints (from build_wall_footprints)
  - Verify wall_solids in available_outputs
- [ ] Execute `resolve_door_positions` with wall_solids and assembled_plan
- [ ] Confirm door_positions in available_outputs
- [ ] Use `publish` to export door_positions when all requirements met

## Cautions
- Requires wall_solids as input; missing components will block progress
- Cannot omit wall extrusion if wall_solids are not present
- Ensure assembled_plan is available before resolving door positions
- Submission requires door_positions to be in confirmed inventory

Current observations and environment feedback always override this skill.