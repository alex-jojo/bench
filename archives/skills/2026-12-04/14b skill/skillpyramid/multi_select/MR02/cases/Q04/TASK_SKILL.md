# Breakout Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply breakout group device control and extend with remote attendee requirements when `breakout_groups`, `presentation`, and `remote_attendees` are all true.

## Possible Strategies
1. Use breakout-group-device-control to ensure a and b are on
2. Extend with remote-attendee requirements from multi-select-mr02-r05 to add d, e, and f
3. Verify all non-required devices are off
4. Confirm readiness with ready() call

## Retrieved Lessons
- breakout-group-device-control: Ensures devices a and b are on when breakout_groups is true
- multi-select-mr02-r05: Adds devices d, e, and f when remote_attendees is true
- multi-select-mr02-r10: Integrates presentation requirements when applicable

## Execution Checklist
1. Verify breakout_groups, presentation, and remote_attendees are all true in booking attributes
2. Ensure devices a and b are on (using breakout-group-device-control logic)
3. Add devices d, e, and f if not already on (based on remote_attendees requirement)
4. Turn off all other devices not in the required set
5. Confirm final state with ready() call

## Cautions
- Device catalog IDs may vary between environments
- Always verify current device states before making changes
- Only apply this configuration when all three attributes (breakout_groups, presentation, remote_attendees) are true
- If any device is already in the correct state, no action is needed for that device

Current observations and environment feedback always override this skill.