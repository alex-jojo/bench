# Meeting Room Configuration for No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based device setup for meetings with no active flags (all attributes false)

## Possible Strategies
Evaluate all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). Apply device activation rules based on attribute conditions. Since all attributes are false, no devices should be enabled.

## Retrieved Lessons
- enable-device-when-attribute: Maps attributes to specific devices (remote_attendees → d, presentation → c, large_meeting → b, breakout_groups → f)
- multi-select-mr02-r16: Shows that when attributes are false, no devices should be enabled
- multi-select-mr02-r07: Confirms attribute-based delegation patterns where devices are only enabled when their corresponding attributes are true

## Execution Checklist
1. Verify all attributes are false (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Confirm no devices are required based on attribute-to-device mapping rules
3. Call ready() to confirm the room is ready with no devices enabled

## Cautions
- Do not assume device requirements from names alone (e.g., "Main lighting" is not automatically required)
- Ensure strict adherence to policy rules even when intuitive expectations conflict
- Verify attribute states before enabling any devices

Current observations and environment feedback always override this skill.