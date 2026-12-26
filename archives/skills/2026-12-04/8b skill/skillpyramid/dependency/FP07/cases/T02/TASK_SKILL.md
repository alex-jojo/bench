# Door Position Resolution with Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using an existing wall network and publish the final deliverable.

## Possible Strategies
1. Confirm wall_network is available in inventory
2. Execute resolve_door_positions to generate door_positions
3. Verify door_positions is successfully created
4. Publish the final deliverable

## Retrieved Lessons
- Use wall_network and room_boundaries for door position resolution (dependency-fp07-r03)
- Leverage wall network preparation for coordinate determination (dependency-fp07-r11)
- Apply door position resolution with wall network preparation (dependency-fp07-r07)

## Execution Checklist
- [ ] Confirm wall_network is present in inventory
- [ ] Execute `resolve_door_positions` to calculate door placements
- [ ] Verify `door_positions` is created in available_outputs
- [ ] Use `publish` to export the deliverable

## Cautions
- Requires wall_network to be already prepared
- Cannot repeat resolve_door_positions once executed
- Ensure no missing dependencies in starting_stock

Current observations and environment feedback always override this skill.