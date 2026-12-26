# Deliver Door Positions from Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates using an assembled floor plan and metric calibration to fulfill the target deliverable.

## Possible Strategies
1. Verify availability of required inputs (`assembled_plan`, `metric_mosaic`)
2. Execute `resolve_door_positions` to determine opening locations
3. Validate output presence before final submission

## Retrieved Lessons
- **sequential-processing-complete-floor-plan**: Requires sequential processing of wall structures for accurate positioning
- **dependency-fp08-r05**: `resolve_door_positions` must occur after wall network construction and room tracing
- **dependency-fp08-r03**: Final publication depends on complete artifact set including door positions

## Execution Checklist
- Confirm `assembled_plan` and `metric_mosaic` are in inventory
- Execute `resolve_door_positions` to generate `door_positions`
- Verify `door_positions` is present in available_outputs
- Use `publish` to submit final deliverable

## Cautions
- Missing `assembled_plan` or `metric_mosaic` requires additional calibration steps
- Ensure all dependencies (wall network, room boundaries) are completed before resolving door positions
- Publication fails without valid `door_positions` in inventory

Current observations and environment feedback always override this skill.