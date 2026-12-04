# Breakout Room Configuration with Presentation and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups, presentations, and remote attendees by enabling required devices and disabling non-essential ones.

## Possible Strategies
1. Enable device f for breakout group support
2. Maintain presentation devices a, b, d, e
3. Ensure remote attendee infrastructure is active
4. Disable non-essential devices like c if present

## Retrieved Lessons
- **breakout-groups-enable-f**: Device f must be on when breakout_groups is true
- **multi-select-mr04-r05**: When breakout_groups and remote_attendees are true, devices d, e, f must be on, and device c must be off
- **multi-select-mr04-r16**: Presentation with remote attendees requires a, b, c, d on and x off (though c may be optional here)

## Execution Checklist
1. Verify breakout_groups is true (confirmed in booking attributes)
2. Check if device f is on:
   - If off, execute `set_device("f", true)`
3. Confirm device c is off:
   - If on, execute `set_device("c", false)`
4. Ensure devices a, b, d, e remain on (already on per observation)
5. Call `ready()` when all required devices are on and others are off

## Cautions
- Device c may not exist in this room configuration; only act if it appears in the on-list
- Device f is explicitly required for breakout groups but may have additional dependencies
- Initial device states may already match target configuration; verify before acting
- Only apply to bookings with breakout_groups, presentation, and remote_attendees all true

Current observations and environment feedback always override this skill.