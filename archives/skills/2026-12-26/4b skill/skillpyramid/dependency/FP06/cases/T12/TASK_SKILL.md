# Floor-Plan Model Completion Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model by processing walls with scheduled door openings, constructing floor slabs, and finalizing calibrated drawings.

## Possible Strategies
1. **Leverage Starting Stock**: Use pre-existing outputs like `assembled_plan`, `door_positions`, and `metric_mosaic` to minimize redundant processing.  
2. **Sequential Processing**: Apply irreversible steps in order: extrude walls → cut openings → build floors → publish.  
3. **Validate Outputs**: Ensure all required artifacts (`floor_slabs`, `walls_with_openings`, `complete_model`) are confirmed in `available_outputs` before submission.

## Retrieved Lessons
- **Sequential Workflow**: Follow the `weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish` sequence (adapted for existing `door_positions`).  
- **Resource Management**: Track work units and calls to avoid over-consumption.  
- **Artifact Validation**: Confirm all deliverables (e.g., `floor_slabs`, `walls_with_openings`) are present in `available_outputs` before `publish`.

## Execution Checklist
1. **Confirm Available Outputs**:  
   - Check `available_outputs` includes `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`.  
   - Ensure `work_units` and `remaining_calls` are sufficient for critical steps.  

2. **Extrude Walls**:  
   - Execute `extrude_walls` to generate `wall_solids` (required for cutting openings).  

3. **Cut Openings**:  
   - Use `cut_openings` with `door_positions` to produce `walls_with_openings`.  

4. **Build Floor Slabs**:  
   - Run `build_floor_slabs` to create `floor_slabs`.  

5. **Publish Complete Model**:  
   - Use `publish` only after all artifacts (`floor_slabs`, `walls_with_openings`, `metric_mosaic`, `assembled_plan`) are confirmed in `available_outputs`.  

## Cautions
- **Avoid Redundant Calibrations**: `calibrate_mosaic` is already in `starting_stock` as `metric_mosaic`; skip if unnecessary.  
- **Door Position Validation**: Ensure `door_positions` align with `walls_with_openings` (no explicit verification in this workflow).  
- **Work Unit Constraints**: Monitor consumption for critical steps (e.g., `extrude_walls`, `cut_openings`).  
- **Irreversible Steps**: Do not repeat completed operations (e.g., `weld_endpoints`).  

Current observations and environment feedback always override this skill.