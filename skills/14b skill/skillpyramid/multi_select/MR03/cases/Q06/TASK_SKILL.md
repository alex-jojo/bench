# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required devices for a meeting room based on attributes like breakout groups and remote attendees using a unified policy.

## Possible Strategies
Evaluate each device against the fixed setup policy using meeting attributes (breakout_groups, remote_attendees) and historical records to determine required devices.

## Retrieved Lessons
- **attribute-based-device-activation**: Devices are conditionally enabled based on meeting attributes. For example, video conferencing terminal (d) is enabled if remote_attendees is true, and shared whiteboard link (f) is enabled if breakout_groups is true.
- **multi-select-mr03-r04**: Provisional skill for breakout groups with remote attendees, indicating that devices like d (video conferencing terminal) and f (shared whiteboard link) are often required in similar scenarios.

## Execution Checklist
1. **Enable `b` (Door occupancy sign)**: Required when `remote_attendees` is true.
2. **Enable `d` (Video conferencing terminal)**: Required when `remote_attendees` is true.
3. **Enable `f` (Shared whiteboard link)**: Required when `breakout_groups` is true.
4. Confirm the room is ready by calling `ready()` after enabling all required devices.

## Cautions
- Do not assume device requirements based solely on device names.
- The policy may require devices that don't directly match meeting attributes.
- Historical records show that failed episodes do not identify missing devices, so careful adherence to the policy is essential.

Current observations and environment feedback always override this skill.