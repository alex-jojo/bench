# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates using available wall network and split axes data, then submit the deliverable.

## Possible Strategies
1. Confirm availability of required inputs (wall_network, split_axes)
2. Execute door position resolution using `resolve_door_positions`
3. Publish final deliverable via `publish` tool

## Retrieved Lessons
- From dependency-fp10-r07: `resolve_door_positions` must precede `publish` to avoid publication rejection
- From dependency-fp10-r18: Wall openings workflow requires door position resolution before cutting openings
- From dependency-fp10-r19: Door positioning depends on wall network and split axes for geometric alignment

## Execution Checklist
- [ ] **Inspect inventory** to confirm wall_network and split_axes are available
- [ ] **Execute `resolve_door_positions`** to generate door_positions output
- [ ] **Publish deliverable** using `publish` tool when door_positions is confirmed

## Cautions
- Do not omit `resolve_door_positions` step - it is the only tool producing door_positions
- Ensure wall_network and split_axes are present before attempting resolution
- Avoid redundant processing of completed operations

Current observations and environment feedback always override this skill.