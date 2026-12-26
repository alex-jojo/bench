# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using wall network data to generate the required `door_positions` output.

## Possible Strategies
1. Validate wall network completeness from starting_stock
2. Execute `resolve_door_positions` directly using available wall_network
3. Confirm output availability before submission

## Retrieved Lessons
- Use `resolve_door_positions` directly when wall_network is available
- Ensure wall_network is validated before execution
- Confirm output presence in available_outputs after execution

## Execution Checklist
- [ ] Inspect available_outputs to confirm wall_network is present
- [ ] Execute `resolve_door_positions` to generate door_positions
- [ ] Inspect available_outputs to confirm door_positions is created
- [ ] Use `publish` to submit deliverable when all requirements are met

## Cautions
- Cannot repeat completed operations
- Requires valid wall_network geometry
- Must verify output presence before submission
- Single-use tool that voids workflow on failure

Current observations and environment feedback always override this skill.