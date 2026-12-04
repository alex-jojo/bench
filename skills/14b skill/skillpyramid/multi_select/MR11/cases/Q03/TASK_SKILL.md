# Meeting Room Breakout & Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for breakout groups and presentations based on booking attributes, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify required device states from breakout_groups and presentation attributes
2. Use breakout-group-device-configuration to handle breakout group requirements
3. Ensure presentation-specific devices are active
4. Verify all non-required devices are turned off

## Retrieved Lessons
- breakout-group-device-configuration: When breakout_groups is true, devices a, b, and f must be on while d, x, and y must be off
- multi-select-mr11-r13: When presentation is true, device a must be on (already covered by breakout group configuration)
- multi-select-mr11-r16: Presentation with remote attendees requires additional devices (not applicable here)

## Execution Checklist
1. Verify current device states: a, b, d, e are on (from observation)
2. Apply breakout group configuration:
   - Turn off d (currently on)
   - Turn on f (currently off)
   - Ensure x and y are off (not mentioned in observation, assume off)
3. Ensure presentation requirements are met:
   - Device a is already on
4. Turn off non-required devices:
   - Turn off e (not required for breakout groups)
5. Confirm all required devices (a, b, f) are on and others are off
6. Call ready() when configuration is complete

## Cautions
- Must verify device states iteratively as changes may affect subsequent checks
- Requires explicit knowledge of device catalog to identify required/optional devices
- If x or y are unexpectedly on, they must be turned off even if not mentioned in initial observation
- Ensure no other devices (c, etc.) are inadvertently left on

Current observations and environment feedback always override this skill.