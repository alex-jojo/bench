# Wall Opening Cutting Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls to full height and cutting scheduled openings, ensuring minimal redundant processing and adherence to single-use constraints.

## Possible Strategies
1. **Extrude Walls**: Generate wall_solids if not already present in the inventory.
2. **Cut Openings**: Apply cut_openings to wall_solids to create walls_with_openings.
3. **Validate Output**: Confirm walls_with_openings is in the confirmed inventory before publishing.

## Retrieved Lessons
- **Extrude Walls**: Use `extrude_walls` to create wall_solids when not already available in the starting_stock.
- **Cut Openings**: Apply `cut_openings` after wall_solids are generated to produce the required deliverable.
- **Inventory Reuse**: Leverage existing wall_network and split_axes for axis-based processing if wall_solids are not needed.

## Execution Checklist
1. **Check Inventory**: Verify if `wall_solids` are available in the confirmed inventory. If not:
   - Run `extrude_walls` to generate `wall_solids`.
2. **Cut Scheduled Openings**:
   - Execute `cut_openings` to produce `walls_with_openings`.
3. **Validate Output**:
   - Confirm `walls_with_openings` is in the available_outputs list.
4. **Publish Deliverable**:
   - Use `publish` only when `walls_with_openings` is confirmed in the inventory.

## Cautions
- **Avoid Repeats**: Do not re-run `extrude_walls` or `cut_openings` if they are already completed.
- **Inventory Dependency**: Ensure `wall_solids` are explicitly generated if not present in the starting_stock.
- **Single-Use Rule**: Processing is single-use; missing inputs or repeated steps void the candidate.
- **Publication Trigger**: Publish only after all required artifacts (e.g., `walls_with_openings`) are confirmed in the inventory.

Current observations and environment feedback always override this skill.