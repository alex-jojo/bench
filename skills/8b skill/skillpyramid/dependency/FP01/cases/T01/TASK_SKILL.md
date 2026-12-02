# Floor-Wall Openings Completion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a complete architectural model with room floors, walls, and all scheduled door openings by following sequential processing steps.

## Possible Strategies
1. **Foundation First**: Build floor slabs as the base layer using `build_floor_slabs`.
2. **Wall Network Creation**: Extract and split wall axes, then weld endpoints to form a coherent network.
3. **Extrusion and Calibration**: Extrude wall footprints into full-height solids, then resolve door positions using wall solids.
4. **Openings and Boundaries**: Cut openings in walls based on resolved door positions, then trace room boundaries.
5. **Final Assembly**: Ensure all required outputs are present before publishing the complete model.

## Retrieved Lessons
- **Floor Slabs Criticality** (from `dependency-fp01-r03`): `floor_slabs` must be explicitly built as a prerequisite for publication. Missing this step invalidates the model.
- **Extrusion Dependency** (from `dependency-fp01-r08`): `extrude_walls` is required to generate `wall_solids`, which are necessary for `cut_openings`.
- **Door Positioning Order** (from `dependency-fp01-r04`): `resolve_door_positions` depends on `wall_solids`, so it must precede `cut_openings`.
- **Modular Workflow** (from `modularized-floor-plan-assembly-schema`): Follow sequential calibration, network creation, extrusion, and room tracing to ensure dependency satisfaction.

## Execution Checklist
1. **Verify Floor Slabs**:  
   - Use `inspect` to confirm `floor_slabs` is in `available_outputs`.  
   - If missing, execute `build_floor_slabs` (costs 1 work unit).  

2. **Construct Wall Footprints**:  
   - Ensure `wall_footprints` exists (from starting stock or via `build_wall_footprints`).  
   - If missing, run `build_wall_footprints` (costs 1 work unit).  

3. **Extrude Walls**:  
   - Check for `wall_solids` via `inspect`.  
   - If absent, execute `extrude_walls` (costs 1 work unit).  

4. **Resolve Door Positions**:  
   - Confirm `wall_solids` is present.  
   - Run `resolve_door_positions` to generate `door_positions` (costs 1 work unit).  

5. **Cut Openings**:  
   - Verify `door_positions` exists.  
   - Execute `cut_openings` to produce `walls_with_openings` (costs 1 work unit).  

6. **Trace Rooms**:  
   - Use `trace_rooms` to generate `room_boundaries` (costs 1 work unit).  

7. **Final Inspection**:  
   - Run `inspect` to ensure `floor_slabs`, `walls_with_openings`, and `room_boundaries` are in inventory.  

8. **Publish Model**:  
   - Use `publish` only when all required outputs are confirmed (costs 0 work units).  

## Cautions
- **Strict Sequence**: Missing any step (e.g., omitting `extrude_walls`) voids the candidate.  
- **Resource Limits**: Monitor work units (12 available) and remaining calls (14). Avoid redundant steps.  
- **Calibration Assumption**: Starting stock includes `source_sheets` and pre-calibrated metrics (`east_metric`, `west_metric`), potentially reducing need for `calibrate_east_sheet`/`stitch_sheets`. Verify `assembled_plan` presence before skipping calibration.  
- **Irreversible Failures**: Repeating steps (e.g., `build_floor_slabs` after it’s already completed) ends the order.  

Current observations and environment feedback always override this skill.