# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-assembly workflow for generating complete floor-plan models containing room floors and walls with scheduled door openings.

## Possible Strategies
Sequential execution of wall network creation, extrusion, door positioning, room boundary identification, and floor slab generation using calibrated plan data.

## Retrieved Lessons
- **floor-plan-model-assembly-composition**: Sequential execution pattern for wall network creation and door positioning
- **floor-plan-model-assembly-pipeline**: Canonical workflow for model assembly from calibrated geometry
- **dependency-fp06-r16**: Resource management for model completion
- **dependency-fp06-r09**: Door positioning and opening scheduling

## Execution Checklist
1. Confirm `assembled_plan` and `metric_mosaic` are in starting_stock (required for wall network calibration)
2. Execute `build_wall_footprints` to create wall footprints
3. Run `extrude_walls` to generate full-height wall solids
4. Use `resolve_door_positions` to locate scheduled openings in model coordinates
5. Apply `cut_openings` to create `walls_with_openings` from wall solids
6. Execute `trace_rooms` to identify room boundaries
7. Build `floor_slabs` using room boundaries
8. Verify both `floor_slabs` and `walls_with_openings` are in confirmed inventory
9. Use `publish` to export the complete_model only when all required artifacts are confirmed

## Cautions
- Avoid repeating completed processing steps (single-use operations)
- Ensure sufficient work_units remain for all required operations
- Verify all dependencies are met before final submission
- `publish` is blocked until both `floor_slabs` and `walls_with_openings` are confirmed
- Do not execute `cut_openings` without first resolving door positions

Current observations and environment feedback always override this skill.