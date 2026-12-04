# Meeting Room Breakout Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to the fixed setup policy for meetings with breakout groups, presentations, and remote attendees.

## Possible Strategies
1. Apply breakout-group policy to ensure devices a and b are on
2. Extend with remote-attendee requirements to activate devices d, e, and f
3. Verify all non-required devices are off
4. Confirm configuration with ready() call

## Retrieved Lessons
- breakout-group-device-control: Ensures devices a and b are on when breakout_groups is true
- multi-select-mr02-r05: Extends setup with remote-attendee requirements to activate d, e, f when remote_attendees is true

## Execution Checklist
1. Verify current booking attributes: breakout_groups=true, presentation=true, remote_attendees=true
2. Confirm required devices: a, b (from breakout_groups), d, e, f (from remote_attendees)
3. Check current on-list: [a, b, c, d, f]
4. Turn off device c (not required)
5. Turn on device e (not currently on)
6. Ensure all other devices are off
7. Call ready() when configuration is complete

## Cautions
- Device catalog details are critical but not explicitly provided; assumptions about device roles may require verification
- Policy dependencies on multiple attributes need careful evaluation
- Only one device should be adjusted at a time to avoid conflicts
- Always verify the final state before calling ready()

Current observations and environment feedback always override this skill.