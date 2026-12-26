# Complete Floor-Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete architectural model with floors and walls that include all scheduled door openings, using available outputs from the starting stock.

## Possible Strategies
1. Extrude wall footprints to create full-height wall solids
2. Cut door openings using existing door positions
3. Build room floor slabs
4. Verify all required components are present before final submission

## Retrieved Lessons
- Leverages wall extrusion, door position resolution, and opening cutting workflow from resolve-door-positions-cut-openings-workflow
- Assumes door_positions are already available in starting_stock
- Requires sequential execution of wall extrusion, door opening cuts, and floor slab creation

## Execution Checklist
- **Check inventory**: Confirm wall_footprints, assembled_plan, metric_mosaic, and door_positions are available
- **Extrude walls**: Execute `extrude_walls` to produce wall_solids (costs 1 work unit)
- **Cut openings**: Apply `cut_openings` to wall_solids using door_positions to create walls_with_openings (costs 1 work unit)
- **Build floors**: Run `build_floor_slabs` to generate floor_slabs (costs 1 work unit)
- **Inspect inventory**: Use `inspect` to verify floor_slabs and walls_with_openings are in available_outputs
- **Submit model**: Use `publish` to export complete_model when all required outputs are confirmed (costs 0 work units)

## Cautions
- Requires 3 work units for core operations (extrusion, cutting, flooring)
- Must execute extrude_walls before cut_openings
- Cannot omit floor slab construction for complete_model
- Failure to include wall_footprints or door_positions voids the candidate
- Ensure 1 remaining call for final submission

Current observations and environment feedback always override this skill.