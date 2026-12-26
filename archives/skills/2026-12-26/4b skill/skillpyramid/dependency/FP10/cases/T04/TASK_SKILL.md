# Walls with Openings Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut using existing wall network data and available tools.

## Possible Strategies
1. **Extrude Walls**: Use `extrude_walls` to create full-height wall solids from existing wall axes.
2. **Cut Openings**: Apply `cut_openings` to the generated wall solids to incorporate scheduled openings.

## Retrieved Lessons
- **Hierarchical Processing**: Follow the order of extruding walls before cutting openings (sequential-floor-plan-construction).
- **Critical Step**: `cut_openings` must be explicitly executed to produce `walls_with_openings` (dependency-fp10-r16).

## Execution Checklist
1. **Confirm Inputs**: Ensure `wall_axes` is available (present in starting stock).
2. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids`.
3. **Validate Wall Solids**: Check that `wall_solids` is in the inventory before proceeding.
4. **Cut Openings**: Execute `cut_openings` to produce `walls_with_openings`.
5. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in the inventory.

## Cautions
- **Resource Limits**: Monitor work units (12 total) and calls (14 total) to avoid exceeding limits.
- **Single-Use Processing**: Do not repeat `extrude_walls` or `cut_openings` once completed.
- **Inventory Dependency**: Ensure `wall_solids` is available before attempting to cut openings.
- **Submission Check**: Verify all required outputs (`walls_with_openings`) are present before using `publish`.

Current observations and environment feedback always override this skill.