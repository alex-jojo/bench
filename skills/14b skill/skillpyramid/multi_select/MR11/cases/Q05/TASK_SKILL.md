# Remote Attendees Meeting Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a meeting with remote attendees, ensuring compliance with the venue's setup policy and historical success criteria.

## Possible Strategies
1. Apply device configuration rules from retrieved skills based on the current booking attributes
2. Verify that all non-required devices are turned off
3. Confirm room readiness using the ready() function

## Retrieved Lessons
- From multi-select-mr11-r07: When remote_attendees is true, device y should be off (but not applicable here as large_meeting is false)
- From multi-select-mr11-r16: When remote_attendees is true, devices x and y should be off (applicable here)
- From breakout-group-device-configuration: When breakout_groups is false, devices d, x, y should be off

## Execution Checklist
1. Confirm current device states: devices "a" and "x" are on
2. Apply rule from multi-select-mr11-r16: Turn off device "x" (remote_attendees is true)
3. Verify no other devices need to be adjusted (no breakout_groups, training, or large_meeting attributes are true)
4. Ensure all required devices are on (device "a" is already on)
5. Call ready() when all non-required devices are off

## Cautions
- Only apply rules that match the current booking attributes exactly
- Do not assume device requirements from skills with different attribute combinations
- Always verify that the final state matches the policy requirements for the current booking

Current observations and environment feedback always override this skill.