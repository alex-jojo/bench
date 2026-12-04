# Room Setup Policy Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply attribute-driven device state rules to configure room devices for meetings with breakout groups, large meetings, presentations, remote attendees, and training sessions.

## Possible Strategies
1. Parse booking attributes (all true: breakout_groups, large_meeting, presentation, remote_attendees, training)
2. Apply attribute-specific device configuration rules:
   - Breakout groups: activate devices a and b
   - Presentation & training: activate devices a, c, e, x
   - Large meeting: activate device c
   - Remote attendees: deactivate device y
3. Adjust devices incrementally from initial state (x and y on)
4. Verify all required devices (a, b, c, e, x) are on and non-required (d, y) are off
5. Confirm readiness with `ready()` when target state matches

## Retrieved Lessons
- **room-configuration-policy**: Use attribute-driven rules to determine device states
- **multi-select-mr05-r19**: Presentation & training require devices a, c, e, x
- **multi-select-mr05-r01**: Breakout groups require devices a and b
- **multi-select-mr05-r07**: Remote attendees & training require a and b, exclude y
- **multi-select-mr05-r14**: Presentation, remote attendees, training require c and e, exclude y

## Execution Checklist
1. Check current on-list: x and y are on
2. Turn on devices a, b, c, e (if not already on)
3. Ensure device x remains on
4. Turn off device y (currently on)
5. Verify devices d is off (not in initial on-list)
6. Confirm all required devices (a, b, c, e, x) are on and non-required (d, y) are off
7. Call `ready()` when target state matches

## Cautions
- Must strictly follow fixed policy without assuming device-specific rules
- Requires careful tracking of initial device states (x, y already on)
- Limited to 12 tool calls including validation steps
- Must handle attribute combinations (all five attributes are true)
- Single episode evidence may not confirm universal rules

Current observations and environment feedback always override this skill.