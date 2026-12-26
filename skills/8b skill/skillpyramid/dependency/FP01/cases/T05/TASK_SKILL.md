# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate the sequential processing of wall networks, footprints, and door positions to produce `walls_with_openings` from calibrated fragments and existing axes.

## Possible Strategies
1. **Form Wall Network**: Use existing `wall_axes` and `split_axes` to weld endpoints into a continuous network.
2. **Generate Wall Solids**: Extrude wall footprints derived from the network.
3. **Resolve Door Positions**: Leverage the `assembled_plan` and network to determine opening locations.
4. **Cut Openings**: Apply resolved door positions to wall solids to produce final output.

## Retrieved Lessons
- **Calibration Dependency**: `split_intersections` and `weld_endpoints` ensure axis coherence for accurate openings (dependency-fp01-r18).
- **Sequential Processing**: Wall extrusion (`extrude_walls`) and door resolution (`resolve_door_positions`) must precede `cut_openings` (dependency-fp01-r14).
- **Resource Management**: Avoid redundant steps; assume `split_axes` and `wall_axes` are already available from starting stock.

## Execution Checklist
- **Check Prerequisites**: Confirm `wall_axes`, `split_axes`, and `assembled_plan` are in inventory.  
- **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network` from `wall_axes` and `split_axes`.  
- **Build Footprints**: Run `build_wall_footprints` using `wall_network` to generate `wall_footprints`.  
- **Extrude Walls**: Apply `extrude_walls` to `wall_footprints` for `wall_solids`.  
- **Resolve Doors**: Use `resolve_door_positions` with `assembled_plan` and `wall_network` to obtain `door_positions`.  
- **Cut Openings**: Perform `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  
- **Publish**: Validate `walls_with_openings` in inventory before using `publish` to finalize.

## Cautions
- **No Redundancy**: Skip steps if outputs like `wall_solids` already exist in inventory.  
- **Order Sensitivity**: Reordering `resolve_door_positions` before `extrude_walls` will fail due to missing `wall_solids`.  
- **Call Limit**: Ensure remaining_calls > 0 before submission; this workflow uses 5 processing steps + 1 publish = 6 calls.  
- **Dependency Gaps**: If `wall_network` is missing, `build_wall_footprints` will fail; ensure `weld_endpoints` completes first.  

Current observations and environment feedback always override this skill.