# Breakout Group Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply breakout group device control policy and verify presentation requirements when breakout_groups is true and presentation is true.

## Possible Strategies
1. Use breakout-group-device-control to ensure core breakout group requirements (a and b on, others off)
2. Verify no additional presentation-specific devices are required since large_meeting is false
3. Confirm final state with ready() call

## Retrieved Lessons
- breakout-group-device-control: Requires devices a and b to be on when breakout_groups is true, with all other devices off
- multi-select-mr02-r10: Contextualizes breakout_groups with presentation but requires large_meeting to be true for additional device activation

## Execution Checklist
1. Verify breakout_groups is true (current booking attribute)
2. Ensure devices a and b are on (core breakout group requirement)
3. Turn off all devices except a and b (current on-list includes d and e which must be turned off)
4. Confirm no additional presentation requirements apply since large_meeting is false
5. Call ready() when target state is achieved

## Cautions
- Presentation requirements are not explicitly defined in retrieved skills when large_meeting is false
- Do not activate device c unless large_meeting is also true
- Always verify final state with ready() call after making changes

Current observations and environment feedback always override this skill.