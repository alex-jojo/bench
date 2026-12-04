# Meeting Room Breakout Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration for breakout groups, presentation, and remote attendees based on booking attributes.

## Possible Strategies
1. Activate breakout group devices (a, b) using shared skill
2. Ensure presentation/remote support devices (d, e) are on
3. Verify no other devices are inadvertently on
4. Call ready() when all conditions are met

## Retrieved Lessons
- breakout-groups-activate-a-b: Ensures devices a and b are on when breakout_groups is true
- multi-select-mr10-r16: Ensures presentation/remote support requires devices d and e to be on
- multi-select-mr10-r11: Shows training/presentation context requires specific device states
- multi-select-mr10-r01: Demonstrates breakout group delegation pattern

## Execution Checklist
1. Confirm breakout_groups is true (current booking has breakout_groups: true)
2. Execute breakout-groups-activate-a-b to ensure devices a and b are on (already on per observation)
3. Verify presentation (true) and remote_attendees (true) require devices d and e to be on (already on per observation)
4. Check for any other devices that should be off (none indicated in current on-list)
5. Call ready() when all required devices are on and others are off

## Cautions
- Device catalog completeness unknown; assume only listed devices exist
- Verify no legacy devices are enabled beyond a, b, d, e
- Do not assume device roles beyond skill context
- Current on-list [a, b, d, e] already matches target state

Current observations and environment feedback always override this skill.