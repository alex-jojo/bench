# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees, ensuring devices are on/off according to the fixed policy tied to attributes.

## Possible Strategies
1. Identify devices required by remote_attendees (true) and other attributes.
2. Turn off devices not required by any attribute.
3. Confirm all required devices are on and others are off.

## Retrieved Lessons
- **room-setup-policy-booking-attributes**: Devices are on if required by at most two attributes.
- **room-configuration-policy-attribute-combinations**: Devices are determined by attribute combinations (e.g., remote_attendees + training).

## Execution Checklist
- **Check initial on-list**: a, b, d, x, y.
- **Determine required devices**: remote_attendees (true) requires a and b (from historical patterns).
- **Turn off non-required devices**: d, x, y (not required by any attribute).
- **Call ready()** after confirming all required devices are on and others are off.

## Cautions
- Ensure no device is left on unnecessarily.
- Verify initial state matches policy before calling ready().
- If devices are already in correct state, call ready immediately.