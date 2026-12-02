# Setup Meeting Room for MR12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with breakout groups, presentation, and remote attendees. Ensure devices align with the booking attributes and confirm readiness.

## Possible Strategies
1. Identify devices required by breakout_groups, presentation, and remote_attendees.
2. Adjust devices to match the target states based on the policy.
3. Confirm readiness by calling `ready()` when all devices are correctly configured.

## Retrieved Lessons
- **Breakout groups (true)**: Device `d` is required (e.g., breakout room equipment).
- **Presentation (true)**: Device `a` is required (e.g., projector or screen).
- **Remote attendees (true)**: Devices `b` and `c` are required (e.g., video conferencing and remote access systems).
- **Non-essential devices**: Devices like `e`, `f`, `x`, and `y` should be off if not required by any attribute.

## Execution Checklist
1. **Check device `e`**: If it is on, turn it off (not required by current attributes).
2. **Check device `c`**: If it is off, turn it on (required for remote attendees).
3. **Confirm readiness**: Call `ready()` when all required devices are on and non-essential devices are off.

## Cautions
- Only adjust devices explicitly required by the policy (e.g., `a`, `b`, `c`, `d`).
- Avoid over-configuration; do not leave devices in states unrelated to the booking attributes.
- If `ready()` is called prematurely, the task may fail. Ensure all devices are correctly configured before calling `ready()`.

Current observations and environment feedback always override this skill.