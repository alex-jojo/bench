# Resolve Door Positions for Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by locating scheduled door openings in model coordinates using existing plan data.

## Possible Strategies
1. Use `resolve_door_positions` to infer door placements from spatial and structural plan data.
2. Leverage pre-existing plan fragments (`assembled_plan`, `metric_mosaic`) to avoid redundant calibration steps.
3. Validate door positions against wall solids and room boundaries before publication.

## Retrieved Lessons
- **construct-floor-plan-model**: Resolves door positions after tracing rooms and welding wall endpoints.
- **sequential-integration-of-structural-and-spatial-components**: Requires `resolve_door_positions` to be called after wall network and room boundary resolution.
- **dependency-fp08-r20**: Validated sequence includes `resolve_door_positions` followed by `publish`.

## Execution Checklist
- Confirm `assembled_plan` and `metric_mosaic` are in the inventory (starting stock).
- Call `resolve_door_positions` to generate `door_positions`.
- Verify `door_positions` is confirmed in the inventory.
- Call `publish` only when all required artifacts (`door_positions`) are confirmed.

## Cautions
- Ensure wall axes and room boundaries are already resolved to avoid incomplete door positioning.
- Do not repeat `resolve_door_positions` if `door_positions` is already confirmed.
- If `door_positions` is missing, the `publish` step will fail unless the tool is explicitly called.
- Current environment feedback always overrides this skill.