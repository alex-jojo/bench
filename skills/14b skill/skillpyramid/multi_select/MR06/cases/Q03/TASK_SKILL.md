# Breakout Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enforce room setup policy for meetings with breakout groups and presentations by applying attribute-specific device configuration rules.

## Possible Strategies
Use breakout_groups and presentation attributes to determine device states, leveraging retrieved skills that handle breakout group device configuration and presentation-specific settings.

## Retrieved Lessons
- breakout-group-device-configuration: Handles breakout group device configuration logic with rules for attribute combinations
- multi-select-mr06-r06: Presentation with breakout groups configuration (turn on d/f, off c when remote_attendees is true)
- multi-select-mr06-r19: Breakout group device configuration patterns for remote training scenarios

## Execution Checklist
1. Check current booking attributes: presentation=true, breakout_groups=true, remote_attendees=false, training=false, large_meeting=false
2. Apply breakout-group-device-configuration rule for (presentation=true, breakout_groups=true):
   - Turn on devices a, b, c, e, f
   - Turn off devices d, y
3. Verify initial device state: a, b, d, e are on (requires turning off d and turning on c, f)
4. Execute device changes one at a time using set_device():
   - If d is on, set_device(d, false)
   - If c is off, set_device(c, true)
   - If f is off, set_device(f, true)
5. Confirm all required devices are on and prohibited devices are off
6. Call ready() when configuration matches target state

## Cautions
- Requires explicit device-to-attribute mapping rules not provided in context
- Must avoid assuming device roles not specified in retrieved skills
- May need to infer from attribute combinations if direct rules are missing
- If initial state already matches target, call ready() immediately

Current observations and environment feedback always override this skill.