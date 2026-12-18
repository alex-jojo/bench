# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with scheduled openings by sequentially processing wall footprints to solids, resolving door positions, and cutting openings using calibration data from starting stock.

## Possible Strategies
1. **Build Wall Footprints**: Construct wall footprints from source sheets to establish structural boundaries.
2. **Extrude Walls**: Convert footprints into full-height wall solids using geometric data.
3. **Resolve Door Positions**: Locate openings using calibration data and wall geometry.
4. **Cut Openings**: Apply door positions to wall solids to produce final walls with openings.

## Retrieved Lessons
- **Wall Solids Dependency**: `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) as prerequisites. (dependency-fp09-r17)
- **Door Position Sequence**: `resolve_door_positions` must follow `extrude_walls` to ensure wall geometry is available for door placement. (dependency-fp09-r07)
- **Calibration Context**: Starting stock includes `west_metric` (calibrated fragment), but `east_metric` is not required for this workflow. (dependency-fp09-r09)

## Execution Checklist
1. **Confirm Inputs**: 
   - Check inventory contains `source_sheets` (starting stock) and `west_metric` (starting stock).
   - Ensure no prior `cut_openings` or `resolve_door_positions` operations have been executed (single-use tools).

2. **Build Wall Footprints**:
   - Execute `build_wall_footprints` to generate `wall_footprints` from source sheets.
   - Verify `wall_footprints` appears in `available_outputs` via `inspect`.

3. **Extrude Walls**:
   - Run `extrude_walls` using `wall_footprints` to produce `wall_solids`.
   - Confirm `wall_solids` is in inventory via `inspect`.

4. **Resolve Door Positions**:
   - Use `resolve_door_positions` with `wall_solids` to generate `door_positions`.
   - Validate `door_positions` is available via `inspect`.

5. **Cut Openings**:
   - Apply `cut_openings` to `wall_solids` and `door_positions` to create `walls_with_openings`.
   - Ensure `walls_with_openings` appears in inventory via `inspect`.

6. **Publish**:
   - Use `publish` only after confirming `walls_with_openings` is in inventory and all required outputs are present.

## Cautions
- **Starting Stock Limitations**: This workflow assumes `source_sheets` and `west_metric` are sufficient. Missing `east_metric` or `assembled_plan` does not invalidate the process.
- **Single-Use Tools**: Repeating steps like `build_wall_footprints` or `extrude_walls` will void the candidate. Verify each output is present before proceeding.
- **Resource Constraints**: Monitor remaining calls and work units. `extrude_walls` and `cut_openings` consume work units; ensure sufficient resources (12 units available).
- **Order Sensitivity**: Skipping `extrude_walls` or `resolve_door_positions` will prevent `cut_openings` from succeeding. Maintain strict sequence.

Current observations and environment feedback always override this skill.