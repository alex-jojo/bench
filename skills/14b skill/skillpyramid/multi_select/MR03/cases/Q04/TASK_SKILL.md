# Attribute-Based Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Activate devices based on meeting attributes (presentation, remote_attendees, breakout_groups) using a unified policy that evaluates each device against up to two attributes.

## Possible Strategies
1. Parse the current meeting attributes: `presentation=true`, `remote_attendees=true`, `breakout_groups=true`, `training=false`, `large_meeting=false`.
2. Map attributes to required devices using the device catalog and policy rules.
3. Enable each required device once, ensuring no extras or omissions.
4. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **attribute-based-device-activation**: Devices are conditionally enabled based on attributes (e.g., projector for presentations, video conferencing for remote attendees).
- **multi-select-mr03-r05**: Confirmed that `b` (door occupancy sign) is required for `remote_attendees=true`, and `f` (shared whiteboard) for `breakout_groups=true`.
- **multi-select-mr03-r09**: `d` (video conferencing) and `f` (shared whiteboard) are required for `remote_attendees=true` and `breakout_groups=true`.

## Execution Checklist
1. **Enable `b` (Door occupancy sign)**: Required when `remote_attendees=true` or `large_meeting=true` (current: `remote_attendees=true`).
2. **Enable `c` (Projector)**: Required when `presentation=true`.
3. **Enable `d` (Video conferencing terminal)**: Required when `remote_attendees=true`.
4. **Enable `e` (Lectern amplification)**: Required when `presentation=true` or `training=true` (current: `presentation=true`).
5. **Enable `f` (Shared whiteboard link)**: Required when `breakout_groups=true` or `training=true` (current: `breakout_groups=true`).
6. **Exclude `a` (Main lighting)**: Not required unless `large_meeting=true` (current: `large_meeting=false`).
7. **Exclude `x`/`y` (Background music/Decorative lights)**: No attributes trigger these.

## Cautions
- Do not assume device requirements based on names (e.g., "main lighting" does not imply automatic activation).
- Verify each device against up to two attributes per the policy.
- Avoid enabling unnecessary devices (e.g., `a` is excluded here).
- Ensure exactly one `ready()` call is reserved for final confirmation.

Current observations and environment feedback always override this skill.