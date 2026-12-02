# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding wall networks into solids, resolving door positions using calibration metrics, and cutting openings based on resolved positions.

## Possible Strategies
1. **Resolve Door Positions**: Use `resolve_door_positions` with `wall_network` and calibration metrics (`east_metric`, `west_metric`) to determine opening locations.
2. **Extrude Walls**: Apply `extrude_walls` to `wall_network` to create full-height `wall_solids`.
3. **Cut Openings**: Execute `cut_openings` with `wall_solids` and resolved `door_positions` to produce `walls_with_openings`.

## Retrieved Lessons
- **Dependency-fp09-r09**: Use `wall_network` and calibration metrics for axis alignment and door position resolution.
- **Wall-openings-workflow**: Coordinate extrusion with door position resolution to ensure openings are placed correctly.
- **Dependency-fp09-r01**: Leverage existing `wall_network` for opening placement without recalibrating fragments.

## Execution Checklist
- **Check `wall_network` availability** (already in starting stock).  
- **Run `resolve_door_positions`** to determine opening locations using `wall_network` and calibration metrics.  
- **Verify `door_positions`** is in `available_outputs` before proceeding.  
- **Execute `extrude_walls`** on `wall_network` to generate `wall_solids`.  
- **Confirm `wall_solids`** appears in `available_outputs`.  
- **Perform `cut_openings`** with `wall_solids` and `door_positions` to produce `walls_with_openings`.  
- **Use `publish`** to export `walls_with_openings` once confirmed in inventory.  

## Cautions
- **Single-use processing**: Do not repeat `extrude_walls` or `cut_openings` if `wall_solids` or `walls_with_openings` are already present.  
- **Resource limits**: Ensure 3 work units remain for extrusion, positioning, and cutting.  
- **Dependency on calibration**: If `east_metric` or `west_metric` are missing, the workflow fails.  
- **Order sensitivity**: Resolve door positions before extrusion to ensure accurate opening placement.  

Current observations and environment feedback always override this skill.