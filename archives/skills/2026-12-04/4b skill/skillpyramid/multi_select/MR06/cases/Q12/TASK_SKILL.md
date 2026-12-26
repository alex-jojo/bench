# Device Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for remote attendees by adjusting device states according to the booking attributes and policy rules.

## Possible Strategies
1. Identify devices required for remote attendance based on booking attributes.
2. Turn on devices needed for remote access (e.g., audio/video equipment).
3. Turn off devices not required by any attributes.
4. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **remote_attendees (true)** requires devices for remote access (e.g., a, b, c).
- **large_meeting (false)** and **training (false)** do not require additional devices.
- **breakout_groups (false)** confirms no need for split-group equipment.

## Execution Checklist
1. Check if device `c` is on. If off, turn it on.
2. Check if device `d` is on. If on, turn it off.
3. Check if device `x` is on. If on, turn it off.
4. Check if device `y` is on. If on, turn it off.
5. Call `ready()` once all required devices are on and others are off.

## Cautions
- Only adjust devices explicitly tied to remote_attendees.
- Avoid changing devices not required by any attributes.
- Ensure the final on-list matches the policy requirements.

Current observations and environment feedback always override this skill.