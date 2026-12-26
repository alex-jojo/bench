# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated walls, floors, and door openings using fragmented drawings and spatial data.

## Possible Strategies
1. Verify required inputs are in starting_stock
2. Build floor slabs from room boundaries
3. Extrude wall footprints into solids
4. Resolve door positions in model coordinates
5. Cut openings in wall solids using door positions
6. Calibrate east/west fragments with assembled plan
7. Ensure all components meet metric requirements

## Retrieved Lessons
- **Sequential Processing**: Must follow build_floor_slabs → extrude_walls → cut_openings sequence (dependency-fp11-r14)
- **Dependency Chain**: Requires wall_footprints (starting_stock) for extrusion, door_positions (starting_stock) for openings (dependency-fp11-r10)
- **Calibration Requirement**: Needs east_metric/west_metric (starting_stock) for metric_mosaic (dependency-fp11-r14)
- **Publication Condition**: Requires floor_slabs, walls_with_openings, and metric_mosaic (dependency-fp11-r14)

## Execution Checklist
- **Check Inventory**: Confirm starting_stock contains assembled_plan, door_positions, east_metric, west_metric, wall_footprints, room_boundaries, split_axes, wall_network
- **Build Floor Slabs**: Use `build_floor_slabs` if floor_slabs not present (requires room_boundaries)
- **Extrude Walls**: Run `extrude_walls` to create wall_solids from wall_footprints
- **Cut Openings**: Execute `cut_openings` with door_positions and wall_solids to produce walls_with_openings
- **Calibrate Mosaic**: Use `calibrate_mosaic` with east_metric and west_metric to generate metric_mosaic
- **Publish**: Call `publish` only when floor_slabs, walls_with_openings, and metric_mosaic are confirmed in inventory

## Cautions
- Starting_stock must include all required fragments and spatial data
- Calibrate_mosaic requires both east/west metrics
- Door positions must be resolved before cutting openings
- Work units must be sufficient for all operations (12 available)
- Submission requires complete_model output
- If any step fails, backtrack to previous checkpoint and retry

Current observations and environment feedback always override this skill.