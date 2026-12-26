# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with scheduled openings cut using existing wall axes and starting stock.

## Possible Strategies
1. Use `extrude_walls` to create wall solids from available wall axes.
2. Apply `cut_openings` to the resulting wall solids to produce the required output.

## Retrieved Lessons
- **sequential-floor-plan-construction**: Hierarchical workflow for assembling walls and openings.
- **dependency-fp10-r14**: Resource management and tool ordering to ensure efficient processing.
- **dependency-fp10-r19**: Tool sequence validation to confirm correct output generation.

## Execution Checklist
1. **Check Inputs**: Ensure `wall_axes` are available in the starting stock.
2. **Generate Wall Solids**: Run `extrude_walls` to produce `wall_solids`.
3. **Cut Openings**: Apply `cut_openings` to `wall_solids` to generate `walls_with_openings`.
4. **Verify Output**: Confirm `walls_with_openings` is in the confirmed inventory.
5. **Publish**: Use `publish` to submit the deliverable when all requirements are met.

## Cautions
- Ensure `wall_solids` are generated before applying `cut_openings`.
- Verify sufficient work units (at least 2 required for `extrude_walls` and `cut_openings`).
- Do not repeat completed processing steps (e.g., `extrude_walls` cannot be rerun).
- Confirm all required outputs are present before submission.

Current observations and environment feedback always override this skill.