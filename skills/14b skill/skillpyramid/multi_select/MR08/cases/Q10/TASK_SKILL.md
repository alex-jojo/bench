# Meeting Room Breakout Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for breakout groups, presentations, and remote attendees based on booking attributes and confirmed device rules.

## Possible Strategies
1. Apply breakout_groups rule to ensure device f is on
2. Verify presentation and remote_attendees requirements for devices a, b, c, d
3. Confirm all non-required devices are off
4. Call ready() when target state is achieved

## Retrieved Lessons
- Device f must be on when breakout_groups is true (from breakout-groups-device-f-on)
- Devices a, b, c, d should be on when presentation and remote_attendees are true (from multi-select-mr08-r16)
- Device x must be off when presentation and remote_attendees are true (from multi-select-mr08-r16)
- Device e should be on only when both breakout_groups and large_meeting are true (from multi-select-mr08-r05)

## Execution Checklist
1. Verify breakout_groups is true: Ensure device f is on (already on in initial observation)
2. Confirm presentation and remote_attendees are true: 
   - Ensure devices a, b, c, d are on (already on in initial observation)
   - Ensure device x is off (not in initial on-list, assume already off)
3. Check large_meeting is false: Device e should remain off (not in initial on-list)
4. Confirm no other devices are unnecessarily on
5. Call ready() when all required devices are on and others are off

## Cautions
- Device rules for a, b, c, d are inferred from patterns but not explicitly defined
- Must avoid turning off devices that might be required by unmentioned attributes
- Limited ability to verify device states beyond f without explicit policy details

Current observations and environment feedback always override this skill.