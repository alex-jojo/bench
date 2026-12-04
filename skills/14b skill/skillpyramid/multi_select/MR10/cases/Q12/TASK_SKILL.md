# Meeting Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration for bookings with remote attendees, ensuring compliance with device policies derived from historical patterns and attribute-based rules.

## Possible Strategies
1. Evaluate remote_attendees attribute as the primary driver for device states
2. Cross-reference with retrieved skills to identify required device states
3. Ensure only necessary devices (a, b, d) remain on while others are powered off
4. Confirm setup with ready() command after verification

## Retrieved Lessons
- breakout-groups-activate-a-b: Devices a and b should be on for group activities, but not required here as breakout_groups is false
- multi-select-mr10-r11: Remote attendees require specific device configurations, suggesting a, b, d should be on
- multi-select-mr10-r16: Presentation and remote support devices need coordinated states, but presentation is false here

## Execution Checklist
1. Confirm booking attributes: remote_attendees=true, presentation=false, training=false, large_meeting=false, breakout_groups=false
2. Verify current on-list: [a, b, d] matches expected state for remote attendees
3. Ensure all other devices are powered off (no evidence of other devices in current observation)
4. Call ready() to confirm room is ready if current state matches target

## Cautions
- Device-policy mappings not explicitly defined in current context
- Requires careful state verification to avoid conflicting device configurations
- Limited action space may restrict verification capabilities
- If other devices (c, e, f, x) are present, they must be explicitly turned off if not required

Current observations and environment feedback always override this skill.