# Wall Preparation with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls with scheduled openings by constructing a wall network from fragmented drawings, resolving door positions, extruding walls into solids, and cutting openings based on resolved positions.

## Possible Strategies
1. **Construct Wall Network**: Use existing `split_axes` and `wall_axes` to weld endpoints and form a coherent `wall_network`.
2. **Resolve Door Positions**: Leverage calibrated fragments (`east_metric`, `west_metric`) and the resolved `wall_network` to determine door placements.
3. **Extrude Walls**: Generate full-height wall solids from footprints derived from the wall network.
4. **Cut Openings**: Apply resolved door positions to wall solids to produce `walls_with_openings`.

## Retrieved Lessons
- **Wall Network Construction**: Requires `split_axes` and `wall_axes` as inputs. Use `weld_endpoints` to create `wall_network` (from `dependency-fp05-r14`).
- **Door Position Dependency**: `resolve_door_positions` depends on `wall_network` (from `dependency-fp05-r11`).
- **Sequential Workflow**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (from `dependency-fp05-r14`).

## Execution Checklist
1. **Verify Wall Network**:  
   - If `wall_network` is missing, execute `weld_endpoints` on `split_axes` to create it.  
   - Confirm `wall_network` is in `available_outputs`.

2. **Build Wall Footprints**:  
   - Execute `build_wall_footprints` using `wall_network` as input.  
   - Ensure `wall_footprints` is generated.

3. **Extrude Walls**:  
   - Run `extrude_walls` with `wall_footprints` to produce `wall_solids`.  
   - Confirm `wall_solids` is in `available_outputs`.

4. **Resolve Door Positions**:  
   - Use `resolve_door_positions` with `wall_network` and calibrated fragments (`east_metric`, `west_metric`) to generate `door_positions`.  
   - Verify `door_positions` is available.

5. **Cut Openings**:  
   - Apply `cut_openings` to `wall_solids` using `door_positions` to produce `walls_with_openings`.  
   - Confirm `walls_with_openings` is in `available_outputs`.

6. **Publish Deliverable**:  
   - Use `publish` to export `walls_with_openings` once all prerequisites are met.  
   - Ensure no missing inputs or repeated operations.

## Cautions
- **No Repeats**: Avoid rerunning completed steps (e.g., `weld_endpoints` or `resolve_door_positions`).  
- **Metric Calibration**: Ensure `east_metric` and `west_metric` are available for accurate door positioning.  
- **Inventory Checks**: Always verify intermediate outputs (`wall_network`, `wall_solids`, `door_positions`) before proceeding.  
- **Submission Readiness**: `publish` requires `walls_with_openings` to be fully confirmed in `available_outputs`.  
Current observations and environment feedback always override this skill.