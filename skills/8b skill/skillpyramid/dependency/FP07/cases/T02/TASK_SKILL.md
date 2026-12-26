# Resolve Door Positions from Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using pre-existing wall network and split axes from the assembled plan.

## Possible Strategies
Leverage the existing wall_network and split_axes to determine door positions through direct calibration using the assembled_plan's metrics.

## Retrieved Lessons
- **dependency-fp07-r03**: Use wall network and axes for door positioning without requiring additional calibration steps.
- **dependency-fp07-r09**: Ensure wall extrusion and opening cuts are not needed here since the required outputs are already available in the starting stock.

## Execution Checklist
1. **Inspect Inventory**: Confirm that `wall_network` and `split_axes` are present in the inventory.
2. **Resolve Door Positions**: Execute `resolve_door_positions` to generate `door_positions` using the `assembled_plan` metrics.
3. **Publish Deliverable**: Use `publish` to submit the `door_positions` once it is available.

## Cautions
- Assumes `wall_network` contains necessary endpoints for accurate door positioning.
- Requires `assembled_plan` for coordinate alignment; ensure it is present in the inventory.
- No need for additional calibration steps as `assembled_plan` is already available.

Current observations and environment feedback always override this skill.