# Meeting Room Device Configuration (No Active Flags)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure all devices are in the correct state for a booking with no active flags (all attributes false), following the venue's setup policy.

## Possible Strategies
1. Analyze booking attributes (all false)
2. Apply setup policy: when no attributes are true, no devices are required to be on
3. Turn off all currently active devices (a, b, d, e)
4. Confirm readiness with ready() call

## Retrieved Lessons
- From breakout-group-device-configuration: Device states are determined by attribute combinations, with specific on/off rules for different scenarios
- From multi-select-mr06-r13: When no breakout groups are needed, device configuration depends on attribute combinations, and readiness requires specific device states

## Execution Checklist
1. Verify booking attributes: presentation=false, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false
2. Confirm current on-list: ["a", "b", "d", "e"]
3. Apply setup policy: No devices required when all attributes are false
4. Turn off devices a, b, d, e one at a time using set_device
5. After all devices are off, call ready() to confirm room readiness

## Cautions
- The setup policy requires explicit rules for device-state-attribute mappings, which are not fully provided in the task context
- Must ensure no devices are left on when no attributes are active
- The ready() call must be made only after all required devices are on and others are off

Current observations and environment feedback always override this skill.