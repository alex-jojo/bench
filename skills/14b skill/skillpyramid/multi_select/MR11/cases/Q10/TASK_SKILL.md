# Configure Breakout Presentation Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enforce venue-specific setup policy for breakout groups, presentations, and remote attendees by adjusting device states according to booking attributes.

## Possible Strategies
1. Apply breakout group configuration (a, b, f on; d, x, y off)
2. Ensure presentation and remote attendees requirements (a, b, c, d on)
3. Resolve conflicts by prioritizing breakout group configuration over presentation requirements

## Retrieved Lessons
- **multi-select-mr11-r16**: Configures presentation devices with remote attendees and handles breakout groups
- **breakout-group-device-configuration**: Toggles specific switches for breakout groups (a, b, f on; d, x, y off)
- **multi-select-mr11-r17**: Handles remote presentations and breakout group reuse

## Execution Checklist
1. Check current device states: a, b, c, d, f are on
2. Turn off device **d** (required by breakout_groups configuration)
3. Confirm devices **a, b, c, f** remain on
4. Ensure devices **x, y** are off (already off per initial observation)
5. Call `ready()` when all required devices are on and others off

## Cautions
- Device **d** may conflict between breakout group and presentation requirements; prioritize breakout group configuration
- Verify all non-required devices (x, y) are off
- If environment feedback contradicts assumptions, re-evaluate device states

Current observations and environment feedback always override this skill.