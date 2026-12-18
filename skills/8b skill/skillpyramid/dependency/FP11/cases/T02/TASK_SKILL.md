# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using pre-existing wall network and assembled plan data to fulfill the target deliverable.

## Possible Strategies
1. Confirm availability of required inputs: `assembled_plan` and `wall_network`
2. Execute `resolve_door_positions` to generate the required output
3. Verify output completeness before submission

## Retrieved Lessons
- **dependency-fp11-r06**: Requires `assembled_plan` and `wall_axes` as prerequisites
- **dependency-fp11-r03**: Wall network formation (`weld_endpoints`, `split_intersections`) must precede door resolution
- **sequential-model-assembly**: Door positions depend on calibrated fragments and structured wall processing

## Execution Checklist
- [ ] **Verify Inputs**: Confirm `assembled_plan` and `wall_network` are in available_outputs
- [ ] **Resolve Positions**: Execute `resolve_door_positions` to generate `door_positions`
- [ ] **Final Validation**: Check `door_positions` is in available_outputs before using `publish`

## Cautions
- Fails if `assembled_plan` or `wall_network` are missing from starting_stock
- Cannot reuse incomplete outputs (e.g., `wall_axes` without `split_intersections`)
- Publication requires all structural components to be explicitly generated

Current observations and environment feedback always override this skill.