# Floor Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural floor plan model incorporating all scheduled door openings through sequential calibration, spatial definition, and finalization.

## Possible Strategies
1. Leverage existing spatial data (wall_network, wall_axes, room_boundaries) for efficient wall construction.
2. Integrate door_positions into wall_solids to create walls_with_openings.
3. Combine assembled_plan with metric_mosaic for final calibration.
4. Sequentially build floor slabs and validate all outputs before publication.

## Retrieved Lessons
- Use wall_network and wall_axes for efficient wall construction (floor-plan-model-construction)
- Apply door_positions to wall_solids for openings (dependency-fp10-r19)
- Combine assembled_plan with metric_mosaic for final calibration (dependency-fp10-r14)
- Ensure door openings are applied after wall structures are fully formed (floor-plan-model-construction)

## Execution Checklist
1. **Verify Wall Structures**: Confirm wall_solids are available (from extrude_walls). If not, execute `extrude_walls` using wall_network.
2. **Apply Door Openings**: Use `cut_openings` with door_positions to create walls_with_openings.
3. **Build Floor Slabs**: Execute `build_floor_slabs` to complete floor structure.
4. **Final Calibration**: Use `calibrate_mosaic` to align assembled_plan with metric_mosaic.
5. **Validate Outputs**: Ensure all required artifacts (floor_slabs, walls_with_openings, complete_model) are in available_outputs.
6. **Publish**: Call `publish` only when all artifacts are confirmed.

## Cautions
- Avoid redundant calibrations; calibrate_mosaic is only needed if fragments require alignment.
- Ensure door openings are applied after wall structures are fully formed to prevent structural conflicts.
- Do not repeat processing steps already completed (e.g., wall_network is pre-existing).
- If split_axes or wall_axes are missing, they may affect wall intersection definitions but are not required for publication.

Current observations and environment feedback always override this skill.