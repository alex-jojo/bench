# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees, ensuring devices are set according to policy and booking attributes.

## Possible Strategies
1. Identify devices required by remote_attendees attribute.
2. Verify initial device states against policy.
3. Adjust devices as needed and confirm readiness.

## Retrieved Lessons
- **remote_attendees (true)** requires devices like `a` (likely audio/video) and `x` (possibly camera/microphone) to be on.
- Initial on-list includes `a` and `x`, which align with remote attendee needs.
- Policy prioritizes devices based on up to two attributes; no other attributes (presentation, training, large_meeting, breakout_groups) are true.

## Execution Checklist
- Confirm `a` and `x` are on (already on in initial state).
- Ensure no other devices are on (initial on-list is [a, x]).
- Call `ready()` as the room is already configured correctly.

## Cautions
- Do not toggle devices unless required by policy.
- If additional devices are needed, verify they are tied to up to two attributes.
- Current observations and environment feedback always override this skill.