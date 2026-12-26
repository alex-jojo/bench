# Configure Breakout Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply multi-attribute device configuration for breakout groups, presentations, large meetings, remote attendees, and training sessions.

## Possible Strategies
1. Use breakout-group-device-control as base for a and b
2. Add remote-attendee devices d, e, f when remote_attendees is true
3. Add presentation/large-meeting device c when both are true
4. Ensure all non-required devices (x, y) are turned off
5. Confirm final state with ready() call

## Retrieved Lessons
- breakout-group-device-control: Ensures specific devices are on for breakout groups (a and b)
- multi-select-mr02-r05: Adds remote attendee requirements (d, e, f) to breakout group setup
- multi-select-mr02-r10: Combines breakout groups with presentation and large-meeting needs (adds c)
- multi-select-mr02-r04: Training/large-meeting breakout groups require e (already covered by remote_attendees)

## Execution Checklist
1. Verify all five attributes (breakout_groups, large_meeting, presentation, remote_attendees, training) are true
2. Ensure devices a and b are on (using breakout-group-device-control logic)
3. If remote_attendees is true, ensure d, e, f are on
4. If presentation and large_meeting are both true, ensure c is on
5. Turn off devices x and y if they are on
6. Confirm all non-required devices are off
7. Call ready() when final state matches policy requirements

## Cautions
- Device IDs may vary between rooms; avoid assuming specific device names
- Must account for all five attributes in configuration logic
- Limited to 12 tool calls, so prioritize efficient state verification
- Conflicting requirements between skills may need resolution through higher-level policies

Current observations and environment feedback always override this skill.