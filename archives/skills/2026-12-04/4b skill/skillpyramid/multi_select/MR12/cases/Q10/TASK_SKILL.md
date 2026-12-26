# Setup Meeting Room for MR12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to the booking attributes: breakout groups (true), presentation (true), and remote attendees (true). Ensure required devices are on, others are off, and confirm readiness.

## Possible Strategies
1. Identify devices required by the booking attributes (breakout groups, presentation, remote attendees).
2. Toggle devices to match the target state.
3. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **Presentation (true)**: Devices `a` (projector) should be on.
- **Remote attendees (true)**: Devices `b` (video conferencing) and `c` (remote access) should be on.
- **Breakout groups (true)**: Device `d` (breakout equipment) should be on.
- **Training (false)**: No training-related devices are required.
- **Large meeting (false)**: No large meeting-specific devices are required.

## Execution Checklist
1. **Check device f**: It is on in the initial state but not required by any attribute. Turn it off.
2. **Verify required devices**: Ensure `a`, `b`, `c`, and `d` are on.
3. **Confirm others are off**: Ensure `f` and any other unlisted devices are off.
4. **Call `ready()`**: Once all required devices are on and others are off.

## Cautions
- Device `f` is not required by any attribute and should be turned off.
- Device mappings (e.g., `d` for breakout groups) are inferred but not explicitly defined in the policy.
- Always verify the final on-list matches the booking attributes before calling `ready()`.
- If any device is incorrectly on or off, adjust it immediately.

Current observations and environment feedback always override this skill.