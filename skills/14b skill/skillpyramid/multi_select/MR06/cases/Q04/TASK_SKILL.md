# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices in a meeting room based on booking attributes (presentation, remote_attendees, breakout_groups) using a predefined policy.

## Possible Strategies
Evaluate each device against booking attributes using the device-enablement-attributes rules, enabling only those explicitly required by the policy.

## Retrieved Lessons
- "device-enablement-attributes" provides rules for device selection based on booking attributes (remote_attendees → d, presentation → c, breakout_groups → f).
- "multi-select-mr06-r12" confirms breakout_groups requires shared whiteboard link (f).

## Execution Checklist
1. Check if `remote_attendees` is true → enable device `d` (Video conferencing terminal).
2. Check if `presentation` is true → enable device `c` (Projector).
3. Check if `breakout_groups` is true → enable device `f` (Shared whiteboard link).
4. Confirm no other devices are enabled (large_meeting and training are false in this case).
5. Call `ready()` after all required devices are enabled.

## Cautions
Do not assume device requirements based on names alone; follow the fixed setup policy which may differ from intuitive expectations. Ensure no extraneous devices are enabled beyond those explicitly required by the attributes.