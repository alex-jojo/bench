# Resolve Door Positions for Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the model coordinates of scheduled door openings using the assembled plan and metric mosaic, then publish the result.

## Possible Strategies
1. Check if `door_positions` is already in the confirmed inventory.
2. If missing, use `resolve_door_positions` with `assembled_plan` and `metric_mosaic` as inputs.
3. Verify the output meets acceptance criteria before publishing.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces the required output `door_positions` when given a plan and metric data.
- **sequential-wall-door-processing**: Workflow context confirms that door positioning follows wall extrusion and room tracing steps.
- **dependency-fp04-r05**: Coordinate alignment requires `assembled_plan` and `metric_mosaic` to ensure consistency between fragments.

## Execution Checklist
1. **Inspect Inventory**: Check if `door_positions` is available in the confirmed outputs.
2. **Run resolve_door_positions**: If missing, execute `resolve_door_positions` with `assembled_plan` and `metric_mosaic` as inputs.
3. **Publish**: Confirm `door_positions` is in the inventory and use `publish` to finalize the deliverable.

## Cautions
- Cannot repeat `resolve_door_positions` if already executed, as it is single-use.
- Requires `assembled_plan` and `metric_mosaic` as inputs; missing inputs void the candidate.
- Publication is only valid when all artifacts (including `door_positions`) are confirmed in the inventory.
- If `metric_mosaic` is missing, prioritize `calibrate_mosaic` or `stitch_sheets` to resolve alignment issues before proceeding.