# Room Setup for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a remote attendees booking by adjusting device states based on the booking attributes.

## Possible Strategies
1. Analyze booking attributes to determine required device states.
2. Toggle devices from the initial on-list to match policy requirements.
3. Confirm readiness by calling `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **remote_attendees (true)**: Devices `a` and `b` must be on.
- **breakout_groups (false)**: Devices `x` and `y` must be off.
- **large_meeting (false)**: Device `d` must be off.

## Execution Checklist
- Check if `d` is on (initially on) → turn off.
- Check if `x` is on (initially on) → turn off.
- Check if `y` is on (initially on) → turn off.
- Call `ready()` when all required devices are on and others are off.

## Cautions
- Device catalog not provided; rely on attribute-policies and initial on-list.
- Avoid over-toggling devices that may already match target states.
- Ensure no device is left on that should be off based on booking attributes.