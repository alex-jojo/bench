# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices in a meeting room according to a fixed setup policy based on booking attributes.

## Possible Strategies
Evaluate each device against the booking's attributes using evidence from historical episodes. Enable only devices explicitly required by the evidence, avoiding assumptions based on device names.

## Retrieved Lessons
- Main lighting (a) is always required (from multi-select-mr04-r09).
- Devices like video conferencing terminal (d) and lectern amplification (e) are conditionally required based on attributes like remote_attendees and training (from multi-select-mr04-r09 and r08).
- Unnecessary devices like background music (x) and shared whiteboard link (f) should be avoided when their required attributes are false (from multi-select-mr04-r09 and r11).

## Execution Checklist
1. Confirm all booking attributes are false (presentation, remote_attendees, training, large_meeting, breakout_groups).
2. Enable main lighting (a) as it is always required.
3. Avoid enabling devices tied to unmet conditions (d, e, b, etc.).
4. Confirm readiness with exactly one device (a) enabled.

## Cautions
Do not assume device requirements based on names alone; strictly follow the policy's attribute-based evaluation. Avoid enabling devices for attributes not explicitly indicated in the booking.

Current observations and environment feedback always override this skill.