# Device Setup for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees, ensuring only necessary devices are enabled.

## Possible Strategies
1. Identify devices required for remote attendees (video conferencing terminal).
2. Enable devices based on venue policy and booking attributes.
3. Confirm readiness by validating the final on-list contains exactly the required devices.

## Retrieved Lessons
- **Video conferencing terminal (d)** is required for remote attendees (as per historical records and policy).
- **Other devices** (e.g., projector, whiteboard, lighting) are not required when remote_attendees is true and other attributes are false.
- Venue policy prioritizes devices directly tied to remote_attendees, excluding unnecessary peripherals.

## Execution Checklist
1. **Enable video conferencing terminal (d)**: Required for remote attendees.
2. Call `ready()` after enabling all required devices.

## Cautions
- Do not enable devices not explicitly required by remote_attendees or policy.
- Verify the final on-list contains only the required device (d) to avoid failure.
- Policy may include fixed devices, but they are only required if directly tied to attributes.

Current observations and environment feedback always override this skill.