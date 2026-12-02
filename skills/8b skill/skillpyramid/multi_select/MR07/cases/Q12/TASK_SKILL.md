# Setup Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a meeting with remote attendees, ensuring all required devices are on and others are off based on booking attributes.

## Possible Strategies
1. Verify remote_attendees is true and other attributes are false.
2. Ensure devices a and b are on (already on).
3. Turn off device d when large_meeting is false.
4. Confirm no other devices need adjustment.

## Retrieved Lessons
- **Remote attendees require a and b on**: From multi-select-mr07-r08, remote_attendees=true mandates devices a and b to be on.
- **Large meetings require d on**: From multi-select-mr07-r08, large_meeting=true requires device d to be on. When false, d should be off.
- **Breakout groups require f off**: From multi-select-mr07-r08, breakout_groups=false mandates device f to be off (already off).

## Execution Checklist
1. **Check remote_attendees status**: Confirm remote_attendees is true.
2. **Verify device a**: Ensure device a is on (already on).
3. **Verify device b**: Ensure device b is on (already on).
4. **Adjust device d**: Turn off device d if large_meeting is false.
5. **Confirm device f**: Ensure device f is off (already off).
6. **Check devices x and y**: No explicit rules require changes; leave as is.
7. **Call ready()**: Once all required devices are on and others are off.

## Cautions
- **Assume policy rules**: Follow inferred rules for large_meeting and remote_attendees even if not explicitly stated.
- **Avoid untested changes**: Do not alter devices without clear policy guidance.
- **Reserve final call**: Ensure calls_left > 0 before calling ready().

Current observations and environment feedback always override this skill.