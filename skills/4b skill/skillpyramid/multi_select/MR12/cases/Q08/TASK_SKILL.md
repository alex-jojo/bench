# Setup Large Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large meeting (large_meeting: true) by turning on required devices and turning off unnecessary ones, ensuring all devices match the venue policy.

## Possible Strategies
1. Identify devices required by the large_meeting attribute and other relevant attributes (e.g., breakout_groups, remote_attendees)
2. Turn on devices that are required by the policy and are currently off
3. Turn off devices that are not required by the policy and are currently on
4. Confirm room readiness with the ready() function

## Retrieved Lessons
- **multi-select-mr12-r05**: Devices a, b, d, f are required for large_meeting and remote_attendees (true) in some scenarios
- **multi-select-mr12-r12**: Training and presentation attributes influence device states, but they are false in this case
- **multi-select-mr12-r07**: Devices e and f are turned off when not required by the booking attributes

## Execution Checklist
1. Check current device states from the on-list: c, e, f, y are on
2. Turn on devices a, b, d (required by large_meeting policy)
3. Turn off devices c, e, y (not required by the current booking attributes)
4. Call ready() after all adjustments

## Cautions
- Avoid over-configuration by only turning on devices required by the policy
- Verify that devices not in the final on-list are explicitly turned off
- Ensure that the final on-list matches the policy's requirements for the booking attributes
- Do not assume device requirements beyond the five defined attributes

Current observations and environment feedback always override this skill.