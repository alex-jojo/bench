# Meeting Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Adjust devices according to the room setup policy for bookings with no active flags (all attributes false).

## Possible Strategies
Evaluate booking attributes against setup policy rules, using retrieved skills to identify device dependencies and configuration patterns for edge cases.

## Retrieved Lessons
- breakout-groups-configuration: Device configuration patterns for breakout groups (sets a and b to on, d and x to off when breakout_groups is true)
- multi-select-mr09-r17: Device state management for meeting rooms (sets a,b,c,d on and e off when breakout_groups is false)
- multi-select-mr09-r07: Handling device states in no-breakout scenarios (sets a,b,c on and f,y off when training and presentation are true)

## Execution Checklist
1. Confirm all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false
2. Compare initial on-list (a, b, d, e) with target states for no-active-flags configuration
3. Execute device state changes one at a time using set_device()
4. Verify all required devices are on and others are off
5. Call ready() when all targets are met

## Cautions
- Requires explicit policy rules for device dependencies
- May need additional information for complex configurations
- Ensure no devices are left on that shouldn't be active when all attributes are false

Current observations and environment feedback always override this skill.