# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using existing spatial data and produce the required deliverable.

## Possible Strategies
1. Verify availability of required spatial data (wall network, room boundaries)
2. Execute door position calculation using available plan data
3. Finalize deliverable through publication

## Retrieved Lessons
- **dependency-fp11-r03**: Door Position Resolution Dependency emphasizes coordinate alignment requiring wall network and room boundaries
- **dependency-fp11-r05**: Wall Openings Workflow highlights spatial relationship processing needing wall solids
- **dependency-fp11-r14**: Model Assembly Sequence demonstrates component dependency logic

## Execution Checklist
- [ ] Confirm availability of `wall_network` (already in starting_stock)
- [ ] Check for `room_boundaries` (not in starting_stock; requires `trace_rooms`)
- [ ] Execute `trace_rooms` to identify room boundaries
- [ ] Use `resolve_door_positions` with available wall network data
- [ ] Verify `door_positions` is generated
- [ ] Use `publish` to deliver final output

## Cautions
- Requires intact wall network and room boundaries
- Fails if critical inputs like room boundaries are missing
- Ensure all dependencies are met before executing `resolve_door_positions`
- Monitor remaining calls (14 available)

Current observations and environment feedback always override this skill.