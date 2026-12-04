# Meeting Room Breakout Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for breakout groups, presentation, and remote attendees based on booking attributes and policy.

## Possible Strategies
1. Apply breakout group rules to activate core devices (a, b)
2. Ensure presentation devices (d, f) are on for presentation=true
3. Enable remote support device (c) for remote_attendees=true
4. Disable non-essential devices not required by current attributes

## Retrieved Lessons
- breakout-groups-activate-a-b: Ensures devices a and b are on when breakout_groups is true
- multi-select-mr10-r16: Connects presentation devices (d, f) and remote support (c) to current attributes
- multi-select-mr10-r11: Provides pattern for disabling non-essential devices

## Execution Checklist
1. Confirm breakout_groups is true - activate devices a and b (already on)
2. Confirm presentation is true - ensure devices d and f are on (d is on, f needs to be turned on)
3. Confirm remote_attendees is true - ensure device c is on (already on)
4. Disable non-essential devices: Turn off device f if it's on (initially on, needs to be turned off)
5. Verify all required devices (a, b, c, d) are on and non-required devices (f) are off
6. Call ready() when configuration is complete

## Cautions
- Device-catalog dependencies may require additional validation
- Attribute combinations not covered by retrieved skills may need ad-hoc policy interpretation
- Always verify device states after each action
- Ensure only one device is modified at a time per environment constraints

Current observations and environment feedback always override this skill.