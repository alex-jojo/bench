# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and presentations by evaluating attributes against the venue's fixed setup policy.

## Possible Strategies
1. Enable **Door Occupancy Sign (b)** always as it is a fixed requirement.
2. Enable **Shared Whiteboard Link (f)** when `breakout_groups = true`.
3. Enable **Projector (c)** for `presentation = true` when the Video Conferencing Terminal (d) is not active (remote_attendees = false).
4. Confirm readiness with `ready()` after enabling all required devices.

## Retrieved Lessons
- **Device Configuration for Training with Remote Attendees and Breakout Groups**: Enables `b` always, `f` for breakout groups, and conditional support for `c`/`e` based on presentation needs.
- **Multi-Select MR08-R16**: Highlights `b` as always required, `f` for breakout groups, and `c` for presentations when `remote_attendees = false`.
- **Multi-Select MR08-R14**: Confirms `f` is required for breakout groups and `c`/`e` for presentations when `d` is inactive.

## Execution Checklist
- **Enable Door Occupancy Sign (b)**: Always required, regardless of other attributes.
- **Enable Shared Whiteboard Link (f)**: Required when `breakout_groups = true`.
- **Enable Projector (c)**: Required for `presentation = true` when `remote_attendees = false` (as `d` is inactive).
- **Call ready()**: Confirm the on-list contains exactly the required devices (`b`, `f`, `c`).

## Cautions
- Avoid enabling unnecessary devices like `e` (Lectern Amplification) or `d` (Video Conferencing Terminal) unless explicitly required.
- Ensure no devices are left off if they are always required (e.g., `b`).
- Verify that `c` is enabled for presentations when `d` is not active.

Current observations and environment feedback always override this skill.