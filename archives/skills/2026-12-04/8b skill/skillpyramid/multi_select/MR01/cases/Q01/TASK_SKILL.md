# Attribute-Driven Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes and initial device states, ensuring all required devices are on and others are off.

## Possible Strategies
1. Evaluate all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Determine target device states using venue policy rules
3. Compare target states with current device states
4. Adjust switches to match target states
5. Confirm room readiness when all required devices are properly configured

## Retrieved Lessons
- Use attribute-driven rules from `attribute-driven-device-configuration` for core logic
- When no attributes are active, default to turning off all devices that are initially on
- Explicitly verify final state matches policy requirements

## Execution Checklist
- Check current device states: a, b, d, e are on
- Since no attributes are active (all false), target state requires all devices to be off
- Call `set_device(a, false)`, `set_device(b, false)`, `set_device(d, false)`, `set_device(e, false)` sequentially
- After all adjustments, call `ready()` to confirm configuration

## Cautions
- Default policy applies when no attributes are active
- Must account for initial device states (a, b, d, e already on)
- Limited to 12 tool calls including final ready() confirmation
- Avoid turning off devices not in the initial on-list
Current observations and environment feedback always override this skill.