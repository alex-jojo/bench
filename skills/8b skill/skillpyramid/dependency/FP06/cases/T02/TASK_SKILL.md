# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate precise door positions in model coordinates using available wall network and axis data, then finalize the deliverable.

## Possible Strategies
1. Verify door_positions is not already available in the inventory
2. Execute resolve_door_positions using wall_network and split_axes from starting_stock
3. Confirm door_positions is successfully generated
4. Submit final deliverable via publish

## Retrieved Lessons
- **Dependency-fp06-r01** confirms resolve_door_positions requires wall_network and split_axes as inputs
- **Complete-model-sequence** shows door position resolution as a critical final step before publication
- **Dependency-fp06-r16** validates that wall_network is foundational for accurate door placement

## Execution Checklist
- [ ] Inspect inventory to confirm door_positions is not already present
- [ ] Execute `resolve_door_positions` using available wall_network and split_axes
- [ ] Verify door_positions is in confirmed inventory
- [ ] Use `publish` when door_positions is the sole required output

## Cautions
- Ensure wall_network and split_axes are available before attempting resolution
- Do not execute if door_positions already exists in inventory
- Verify no prior calibration steps (like calibrate_mosaic) are required, as starting_stock already includes necessary fragments

Current observations and environment feedback always override this skill.