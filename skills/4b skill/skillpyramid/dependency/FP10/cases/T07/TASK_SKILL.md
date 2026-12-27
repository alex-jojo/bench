# Wall Opening Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls for scheduled openings by generating full-height wall solids and cutting openings to produce `walls_with_openings`.

## Possible Strategies
1. **Generate Wall Solids**: Use `extrude_walls` to create full-height wall solids from the available `assembled_plan`.
2. **Cut Scheduled Openings**: Apply `cut_openings` to the generated wall solids to produce `walls_with_openings`.
3. **Publish**: Confirm `walls_with_openings` is in the inventory and call `publish` to finalize the deliverable.

## Retrieved Lessons
- **Extrude Walls**: Use `extrude_walls` to generate wall_solids from the `assembled_plan` (floor-plan-model-construction).
- **Cut Openings**: Apply `cut_openings` to wall_solids to produce `walls_with_openings` (dependency-fp10-r19).
- **Publish**: Only call `publish` when all required outputs (`walls_with_openings`) are confirmed in `available_outputs` (floor-plan-model-construction).

## Execution Checklist
1. **Check Wall Solids**: Confirm `wall_solids` is available. If not, execute `extrude_walls` using `assembled_plan` as input.
2. **Cut Openings**: Run `cut_openings` on `wall_solids` to generate `walls_with_openings`.
3. **Verify Output**: Ensure `walls_with_openings` is in `available_outputs`.
4. **Submit**: Call `publish` to deliver the final result.

## Cautions
- **Ordering**: `extrude_walls` must precede `cut_openings` to avoid missing inputs.
- **Single-Use Tools**: Do not repeat `extrude_walls` or `cut_openings` as they are single-use and irreversible.
- **Inventory Check**: Always verify `walls_with_openings` is present before calling `publish` to avoid voiding the candidate.
- **Starting Stock**: The `assembled_plan` from starting_stock may bypass calibration steps, but `wall_solids` must still be explicitly generated.

Current observations and environment feedback always override this skill.