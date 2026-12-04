# Meeting Room Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a presentation meeting with no breakout groups, remote attendees, or training, ensuring only required devices are on.

## Possible Strategies
1. Apply attribute-specific rules for presentation: true and breakout_groups: false
2. Turn off devices not required by the policy
3. Verify final state matches target before calling ready()

## Retrieved Lessons
- From `multi-select-mr06-r17`: When breakout_groups is false, apply attribute-specific rules:
  - Turn on device `a` when presentation is true
  - Turn off device `e` when training is false
  - Turn off device `d` when remote_attendees is false
  - Leave devices `b` and `c` off when large_meeting is false
- From `multi-select-mr06-r06`: Presentation-specific rules take precedence when breakout_groups is false

## Execution Checklist
1. Confirm current booking attributes: presentation=true, breakout_groups=false
2. Verify initial on-list: a, b, d, e are on
3. Execute device adjustments:
   - Turn off device `b` (not required for presentation without breakout groups or large meeting)
   - Turn off device `d` (remote_attendees is false)
   - Turn off device `e` (training is false)
4. Confirm final on-list matches target: only device `a` is on
5. Call `ready()` when all devices match target state

## Cautions
- Never assume device mappings not explicitly defined in the policy
- Verify device state after each change to avoid conflicts
- If initial state already matches target, call `ready()` immediately
- Must account for initial device states in the observation

Current observations and environment feedback always override this skill.