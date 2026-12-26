# Deliver Door Positions from Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using an existing wall network and split axes to fulfill the target deliverable.

## Possible Strategies
1. Confirm prerequisite artifacts (`wall_network`, `split_axes`) are present in the inventory
2. Execute `resolve_door_positions` to generate the required output
3. Validate inventory completeness before submission

## Retrieved Lessons
- **dependency-fp10-r01**: Requires `wall_network` and `split_axes` as foundational inputs
- **floor-plan-construction-workflow**: Demonstrates modular processing sequence for floor plan components
- **dependency-fp10-r04**: Emphasizes necessity of explicit floor slab construction for model completeness (though not directly applicable here)

## Execution Checklist
- [ ] **Inspect inventory** to confirm `wall_network` and `split_axes` are available
- [ ] **Execute** `resolve_door_positions` (no inputs required beyond available inventory)
- [ ] **Verify** `door_positions` appears in available_outputs
- [ ] **Submit** using `publish` when all required outputs are confirmed

## Cautions
- Assumes `wall_network` and `split_axes` are already available; does not handle missing prerequisites
- Does not include calibration steps (e.g., `calibrate_east_sheet`) as they are not required with existing `metric_mosaic`
- Requires strict inventory verification before submission to avoid voided candidates

Current observations and environment feedback always override this skill.