# Room Setup for Breakout with Presentation and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a breakout session with presentation and remote attendees, ensuring devices are set according to the booking attributes.

## Possible Strategies
1. Map booking attributes (breakout_groups, presentation, remote_attendees) to device requirements.
2. Identify devices already in the correct state.
3. Adjust devices to the target state based on policy rules.
4. Confirm the room is ready by calling `ready()`.

## Retrieved Lessons
- **Presentation and remote_attendees** require devices `a, b, c, d` to be on (from multi-select-mr08-r16).
- **Breakout_groups** require devices `c, e, f` to be on (from multi-select-mr08-r02).
- **Remote_attendees** may require additional devices like `e` (from multi-select-mr08-r06).
- **Device f** is required for breakout groups (from multi-select-mr08-r02).

## Execution Checklist
1. **Check current on-list**: Devices `a, b, c, d, f` are on. Device `e` is off.
2. **Set device e to on** (required for breakout_groups and remote_attendees).
3. **Verify all required devices are on**: `a, b, c, d, e, f` should be on.
4. **Ensure no unnecessary devices are on**: Confirm devices not in the on-list (e.g., `x`, `y`) are off.
5. **Call `ready()`** once all devices are correctly configured.

## Cautions
- Do not toggle devices already in the correct state.
- Verify device catalog alignment with policy rules.
- If the initial state matches the target, call `ready()` immediately.
- Only use `set_device` for devices in the on-list; avoid toggling others.