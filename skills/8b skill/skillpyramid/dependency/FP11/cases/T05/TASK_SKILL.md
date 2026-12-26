# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially generating wall solids, resolving door positions, and applying openings.

## Possible Strategies
1. **Build Wall Footprints**: Use `build_wall_footprints` to establish foundational wall geometry.
2. **Extrude Walls**: Generate full-height wall solids using `extrude_walls` from footprints.
3. **Resolve Door Positions**: Determine opening locations with `resolve_door_positions` using assembled plan metrics.
4. **Cut Openings**: Apply openings to wall solids via `cut_openings` with resolved door positions.
5. **Publish**: Finalize delivery using `publish` once `walls_with_openings` is confirmed.

## Retrieved Lessons
- **Dependency Order**: Wall footprints must precede extrusion, and door positions require wall solids (from dependency-fp11-r05).
- **Metric Calibration**: `assembled_plan`, `east_metric`, and `west_metric` ensure alignment (from dependency-fp11-r16).
- **Failure Mitigation**: Skip `split_intersections`/`weld_endpoints` since they are not required for this target (from dependency-fp11-r10).

## Execution Checklist
- **Check**: Confirm `wall_footprints` exists (build if missing).  
- **Action**: `build_wall_footprints` → produces `wall_footprints`.  
- **Check**: Verify `wall_solids` is available (extrude if needed).  
- **Action**: `extrude_walls` → produces `wall_solids`.  
- **Check**: Ensure `door_positions` is generated (resolve if missing).  
- **Action**: `resolve_door_positions` → produces `door_positions`.  
- **Check**: Confirm `walls_with_openings` is in inventory.  
- **Action**: `cut_openings` → produces `walls_with_openings`.  
- **Check**: Validate all required outputs (`walls_with_openings`, `assembled_plan`, `east_metric`, `west_metric`) are present.  
- **Action**: `publish` → finalizes delivery.

## Cautions
- **Metric Calibration**: Ensure `assembled_plan`, `east_metric`, and `west_metric` are available before resolving door positions.  
- **Wall Solids Dependency**: `cut_openings` requires `wall_solids`; extrude walls if footprints exist but solids are missing.  
- **No Redundant Steps**: Skip `split_intersections`/`weld_endpoints` as they are not needed for this workflow.  
- **Resource Limits**: Monitor work units (12 available) and calls (14 remaining) to avoid exceeding limits.  

Current observations and environment feedback always override this skill.