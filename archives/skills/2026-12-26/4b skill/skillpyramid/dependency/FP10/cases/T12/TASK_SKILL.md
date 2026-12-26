# Assemble Complete Model with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the floor-plan model by integrating existing architectural elements (assembled_plan, door_positions) with scheduled door openings through sequential wall/room integration and opening refinement.

## Possible Strategies
1. Leverage pre-existing `assembled_plan` and `door_positions` as starting points
2. Apply door openings to walls using `cut_openings` after wall extrusion
3. Construct floor slabs using `build_floor_slabs` tied to room boundaries
4. Use `weld_endpoints` to connect wall networks
5. Validate all required outputs before submission

## Retrieved Lessons
- **Hierarchical Processing**: Follow the sequence of wall-axis preparation → wall network → room boundaries → floor slabs → wall footprints → wall extrusion → opening cutting
- **Resource Optimization**: Use starting stock artifacts (assembled_plan, metric_mosaic) to avoid redundant calibration
- **Fragment Coordination**: Maintain alignment between wall networks (`wall_network`) and room boundaries (`room_boundaries`)

## Execution Checklist
1. **Validate Starting Stock**  
   - Confirm `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `wall_network` are present

2. **Resolve Door Positions**  
   - Use `resolve_door_positions` to map openings to model coordinates (already in starting stock)

3. **Build Floor Slabs**  
   - Execute `build_floor_slabs` using `room_boundaries` for floor integration

4. **Construct Wall Footprints**  
   - Apply `build_wall_footprints` to define wall base outlines

5. **Extrude Walls**  
   - Generate full-height walls via `extrude_walls` using `wall_network`

6. **Cut Openings**  
   - Use `cut_openings` to incorporate door positions into wall solids

7. **Final Assembly**  
   - Confirm all outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`) are in confirmed inventory
   - Execute `publish` when all artifacts are validated

## Cautions
- **Order Dependency**: Apply `resolve_door_positions` before wall extrusion to ensure proper opening alignment
- **Resource Management**: Monitor work_units (12 available) to avoid exceeding limits
- **Single-Use Processing**: Do not repeat `extrude_walls` or `cut_openings` after they've been completed
- **Inventory Check**: Verify `available_outputs` includes all required artifacts before submission
- **Calibration**: Skip `stitch_sheets`/`calibrate_mosaic` if `assembled_plan` is already in starting stock

Current observations and environment feedback always override this skill.