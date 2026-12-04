# Breakout Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to the fixed setup policy when breakout_groups and remote_attendees are both true.

## Possible Strategies
1. Activate core breakout devices (a, b) using breakout-group-device-control
2. Add remote attendee support devices (d, e, f) per multi-select-mr02-r05
3. Ensure conflicting devices (x, c) are explicitly turned off

## Retrieved Lessons
- breakout-group-device-control: Ensures core breakout devices (a, b) are on when breakout_groups is active
- multi-select-mr02-r05: Adds remote attendee requirements when both breakout_groups and remote_attendees are true (devices d, e, f must be on, device c must be off)

## Execution Checklist
1. Verify booking attributes: breakout_groups=true and remote_attendees=true
2. Ensure devices a and b are on (per breakout-group-device-control)
3. Ensure devices d, e, and f are on (per multi-select-mr02-r05)
4. Ensure devices x and c are off (conflicting devices from initial observation)
5. Confirm no other devices are on
6. Call ready() when all requirements are met

## Cautions
- Initial state may have conflicting devices (like x) that need explicit deactivation
- Device catalog completeness is critical; unknown devices may require additional policy checks
- Always verify device states after each change due to potential state conflicts

Current observations and environment feedback always override this skill.