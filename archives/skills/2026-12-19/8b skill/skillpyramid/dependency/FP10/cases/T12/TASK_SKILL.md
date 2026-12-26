# Complete Floor and Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floor slabs and walls featuring door openings using available drawing components and required outputs.

## Possible Strategies
1. Verify wall solids with openings from existing outputs
2. Confirm floor slabs are generated from available data
3. Ensure all door positions are resolved and integrated
4. Assemble complete model using required components

## Retrieved Lessons
- **Extrude-and-Cut**: Extrude walls from footprints before cutting openings using door positions
- **Dependency-Fp10-R11**: Construct floor slabs after preparing walls through extrusion and opening cuts
- **Dependency-Fp10-R10**: Resolve door positions first to enable accurate opening placement
- **Extrude-Walls-Before-Cut-Openings**: Maintain processing order for wall solids and openings

## Execution Checklist
1. **Verify Prerequisites**: 
   - Confirm `wall_footprints` and `wall_network` are available from starting stock
   - Ensure `door_positions` are pre-resolved from starting stock

2. **Extrude Walls**: 
   - Use `extrude_walls` to generate `wall_solids` from `wall_footprints`
   - Verify `wall_solids` appears in `available_outputs`

3. **Cut Openings**: 
   - Apply `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`
   - Confirm `walls_with_openings` is in `available_outputs`

4. **Build Floor Slabs**: 
   - Execute `build_floor_slabs` using `room_boundaries` (derived from `trace_rooms`)
   - Ensure `floor_slabs` appears in `available_outputs`

5. **Final Validation**: 
   - Check `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are in inventory
   - Confirm all required outputs for `complete_model` are present

6. **Publish**: 
   - Use `publish` to export the complete model when all artifacts are validated

## Cautions
- Requires `wall_footprints` and `wall_network` from starting_stock
- Depends on pre-resolved `door_positions` from starting_stock
- Must maintain processing order: extrude_walls → cut_openings → build_floor_slabs
- Cannot proceed without valid `wall_solids` or `room_boundaries`
- Ensure `metric_mosaic` is validated before final submission

Current observations and environment feedback always override this skill.