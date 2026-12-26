# Resolve Door Positions from Architectural Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates from an assembled architectural plan using metric calibration and wall processing dependencies.

## Possible Strategies
1. Verify availability of wall_solids (required for door position resolution)
2. Generate wall_solids through extrusion if needed
3. Resolve door positions using spatial calibration
4. Submit final door_positions output

## Retrieved Lessons
- **Wall Solids Dependency**: `resolve_door_positions` requires `wall_solids` (from `extrude_walls`) as per dependency-fp08-r07
- **Sequential Processing**: Must follow `weld_endpoints` → `build_wall_footprints` → `extrude_walls` sequence from dependency-fp08-r16
- **Metric Calibration**: Utilize `metric_mosaic` from starting_stock for spatial alignment

## Execution Checklist
1. **Check Wall Network**: Confirm `wall_network` exists (from `weld_endpoints`)  
   - If missing: `weld_endpoints` (produces: wall_network)

2. **Verify Wall Footprints**: Ensure `wall_footprints` is available  
   - If missing: `build_wall_footprints` (produces: wall_footprints)

3. **Generate Wall Solids**: Confirm `wall_solids` exists  
   - If missing: `extrude_walls` (requires: wall_network, wall_footprints → produces: wall_solids)

4. **Resolve Door Positions**: Execute `resolve_door_positions` (requires: wall_solids, metric_mosaic → produces: door_positions)

5. **Final Submission**: Use `publish` when `door_positions` is in available_outputs

## Cautions
- Requires `wall_solids` as prerequisite for door position resolution
- Must follow sequential dependency chain to avoid invalidation
- Starting_stock lacks explicit wall processing artifacts; full dependency chain may be required
- Cannot parallelize critical steps like `extrude_walls` and `resolve_door_positions`

Current observations and environment feedback always override this skill.