# Meeting Room Breakout & Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for breakout groups and presentations based on booking attributes, ensuring required devices are on and others are off.

## Possible Strategies
1. Apply breakout groups configuration (devices a/b on, d/x off)
2. Ensure presentation-specific requirements are met
3. Verify all non-required devices are off
4. Confirm readiness with ready() call

## Retrieved Lessons
- breakout-groups-configuration: When breakout_groups is true, devices a and b must be on, and d and x must be off.
- multi-select-mr09-r16: For presentations with remote attendees, devices a, b, c, d should be on and f, x off. This is contextually relevant for presentation configuration.

## Execution Checklist
1. Verify current device states (on-list contains a, b, d, e)
2. Turn off device d (required for breakout_groups configuration)
3. Turn off device e (not required for breakout_groups/presentation)
4. Confirm devices a and b remain on (already in correct state)
5. Ensure device x is off (not in initial on-list, assumed off)
6. Verify no other devices (c, f, y) are on (not in initial on-list, assumed off)
7. Call ready() when all required devices are on and others are off

## Cautions
- Device x is referenced in configuration rules but not in initial observation
- Device e is on initially but not required for current attributes
- Ensure no other devices (c, f, y) are inadvertently on
- Always verify final state with ready() call

Current observations and environment feedback always override this skill.