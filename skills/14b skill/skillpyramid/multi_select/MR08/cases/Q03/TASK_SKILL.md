# Breakout Groups and Presentation Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and presentations, ensuring required devices are on and others off per the venue's setup policy.

## Possible Strategies
1. Evaluate booking attributes (breakout_groups: true, presentation: true)
2. Apply breakout_groups-specific rules (ensure device f is on)
3. Apply presentation-specific rules (if any, based on retrieved skills)
4. Confirm all required devices are on and non-required devices are off

## Retrieved Lessons
- **breakout-groups-device-f-on**: Device f must be on when breakout_groups is true
- **multi-select-mr08-r05**: When breakout_groups is true, device f is on (via reuse), and d/e may be on if large_meeting is also true
- **multi-select-mr08-r19**: When breakout_groups and training are both true, devices a/e are on and y is off (not applicable here as training is false)

## Execution Checklist
1. Check if breakout_groups is true in the booking attributes
   - If true, ensure device f is on (using set_device("f", true))
2. Check if presentation is true in the booking attributes
   - No explicit rules found for presentation-only device requirements
3. Verify current on-list: ["a", "b", "d", "e"]
   - No rules indicate these need to be turned off
4. Confirm no other devices are on (initial observation shows none)
5. Call ready() when all required devices are on and others off

## Cautions
- Only breakout_groups-related rules are explicitly supported in retrieved skills
- Presentation-only device requirements are not defined in available rules
- Ensure device f is on (critical for breakout_groups)
- Avoid turning off devices a, b, d, e unless explicitly required by policy

Current observations and environment feedback always override this skill.