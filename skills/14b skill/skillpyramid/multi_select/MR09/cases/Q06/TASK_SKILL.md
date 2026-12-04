# Breakout Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Implement room setup policy for breakout groups and remote attendees by configuring devices a, b, d, x, and y according to the venue's fixed setup policy.

## Possible Strategies
1. Apply breakout-groups-configuration to set a/b on and d/x off
2. Enable device y for remote attendees
3. Verify all required devices are on and others are off

## Retrieved Lessons
- breakout-groups-configuration: When breakout_groups is true, devices a and b must be on, and d and x must be off
- multi-select-mr09-r14: When remote_attendees is true, device y must be on

## Execution Checklist
1. Check current device states (on-list) and booking attributes
2. If breakout_groups is true:
   - Ensure devices a and b are on (set if needed)
   - Ensure devices d and x are off (set if needed)
3. If remote_attendees is true:
   - Ensure device y is on (set if needed)
4. Verify all required devices are on and others are off
5. Call ready() when configuration is complete

## Cautions
- Always check device states incrementally and verify after each change
- Do not assume initial states for devices not listed in the on-array
- Device catalog details may affect which devices are considered "non-breakout"
- Attribute combinations may require additional validation beyond current lessons

Current observations and environment feedback always override this skill.