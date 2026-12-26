# Device Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for remote attendees by activating required devices and deactivating others, based on the booking attributes and policy.

## Possible Strategies
1. Identify devices required by the "remote_attendees" attribute.
2. Adjust devices from their current state to match the policy's target configuration.
3. Confirm the room is ready using `ready()`.

## Retrieved Lessons
- **remote_attendees** requires devices like `a` to be on (confirmed by trajectory steps).
- **x** is not explicitly required by any attribute and should be off if not needed.
- Policy allows up to two attributes per device, but only "remote_attendees" is active here.

## Execution Checklist
- Check if `x` is on. If yes, turn it off.
- Ensure `a` is on (already in initial state).
- Call `ready()` after confirming all required devices are on and others are off.

## Cautions
- Do not toggle devices already in the correct state (e.g., `a` is already on).
- If `x` is initially off, no action is needed.
- Always call `ready()` exactly once to finalize the configuration.

Current observations and environment feedback always override this skill.