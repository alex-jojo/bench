# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices according to the fixed setup policy for a meeting with breakout groups, large meeting, presentation, remote attendees, and training attributes.

## Possible Strategies
1. Apply breakout group device configuration rules for attribute combinations
2. Ensure remote training requirements are met with breakout group handling
3. Verify presentation/remote attendees requirements with breakout group integration
4. Confirm all required devices are on and prohibited devices are off

## Retrieved Lessons
- **breakout-group-device-configuration**: Device configuration for breakout groups depends on attribute combinations. For (presentation=true, training=true, breakout_groups=true), turn on a, b, c, e, f and turn off d, y.
- **multi-select-mr06-r19**: For remote training in large breakout groups, ensure a, b, e are on and y is off.
- **multi-select-mr06-r06**: When presentation and remote attendees are true, turn on d and f, turn off c, while delegating breakout group configurations.

## Execution Checklist
1. Check if `breakout_groups` is true (it is)
2. Identify attribute combination: presentation=true, training=true, remote_attendees=true, large_meeting=true, breakout_groups=true
3. Apply rule for (presentation=true, training=true, breakout_groups=true):
   - Turn on devices a, b, c, e, f
   - Turn off devices d, y
4. Verify initial state: x and y are on
5. Execute device changes:
   - Turn off x (if not required)
   - Turn off y (required)
   - Turn on a, b, c, e, f (if not already on)
   - Ensure d is off
6. Confirm all required devices are on and prohibited devices are off
7. Call `ready()` to confirm room readiness

## Cautions
- Requires accurate mapping of attributes to devices
- May need multiple device adjustments
- Must avoid exceeding 12 action calls
- Verify device states after each change
- Ensure no conflicting device states exist

Current observations and environment feedback always override this skill.