# Meeting Room Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a presentation meeting with no remote attendees, ensuring compliance with the fixed setup policy.

## Possible Strategies
1. Evaluate booking attributes (presentation=true, remote_attendees=false)
2. Verify current device states against policy requirements
3. Adjust devices as needed based on retrieved skill patterns
4. Confirm readiness when target state achieved

## Retrieved Lessons
- breakout-groups-activate-a-b: Ensures devices a and b are on when breakout_groups is true (not applicable here)
- multi-select-mr10-r11: Shows that when presentation=true and remote_attendees=false, devices a, b, d, e should be on
- multi-select-mr10-r16: Indicates presentation=true requires devices d and e to be on, with remote_attendees=false implying other devices should be off

## Execution Checklist
1. Confirm booking attributes: presentation=true, remote_attendees=false
2. Verify current on-list: [a, b, d, e]
3. Check if any other devices are unexpectedly on (not mentioned in observation)
4. If current state matches policy requirements, call ready()
5. If discrepancies found, adjust devices one at a time using set_device()

## Cautions
- Do not assume device roles not explicitly defined in policy
- Verify all non-required devices are off (no evidence of other devices in observation)
- Limited to 12 tool calls - prioritize verification over unnecessary adjustments
- The initial state may already be correct, avoiding the need for device changes

Current observations and environment feedback always override this skill.