# Meeting Room Breakout & Remote Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure device settings for meetings with breakout groups and remote attendees using attribute-driven device enablement rules.

## Possible Strategies
Evaluate booking attributes (breakout_groups and remote_attendees) against device enablement rules, enabling only required devices and confirming readiness with exact configuration.

## Retrieved Lessons
- device-enablement-attributes: Enables devices based on specific booking attributes (remote_attendees → d, breakout_groups → f)
- multi-select-mr06-r12: Confirms shared whiteboard link (f) is required for breakout groups
- multi-select-mr06-r16: Demonstrates attribute-based enablement for training sessions with breakout groups

## Execution Checklist
1. Check if `remote_attendees` is true → enable device `d` (Video conferencing terminal)
2. Check if `breakout_groups` is true → enable device `f` (Shared whiteboard link)
3. Confirm no other devices are enabled (presentation, training, large_meeting attributes are false)
4. Call `ready()` when the on-list contains exactly `d` and `f`

## Cautions
Do not assume device requirements based solely on attribute names; follow the fixed setup policy strictly. Verify device requirements against the reference material rather than making assumptions about attribute-device mappings. 

Current observations and environment feedback always override this skill.