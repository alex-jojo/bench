# Breakout Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure devices are configured for breakout groups with remote attendees, activating required devices and deactivating non-essential ones.

## Possible Strategies
1. Enable device f for breakout groups using breakout-groups-enable-f skill
2. Activate devices d, e for remote breakout support
3. Ensure devices a and b remain on for remote attendees
4. Deactivate device x which is not required in this configuration

## Retrieved Lessons
- breakout-groups-enable-f: Enable device f when breakout_groups is true
- multi-select-mr04-r05: When breakout_groups and remote_attendees are true, devices d, e, f must be on; device c must be off
- multi-select-mr04-r16: When remote_attendees is true, device x must be off

## Execution Checklist
1. Verify breakout_groups and remote_attendees attributes are both true
2. Ensure device f is on (use breakout-groups-enable-f if needed)
3. Ensure devices d and e are on
4. Ensure device b is on
5. Ensure device x is off
6. Confirm all non-required devices (c, x) are off
7. Call ready() when all target devices are on and others are off

## Cautions
- Device f may not be the only breakout-related device needed
- Remote attendee requirements may involve additional audio/video configuration
- Initial device states may conflict with target configuration
- Device x must be explicitly turned off even if not mentioned in other rules

Current observations and environment feedback always override this skill.