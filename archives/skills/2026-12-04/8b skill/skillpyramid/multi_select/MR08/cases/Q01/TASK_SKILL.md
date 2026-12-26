# Meeting Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to a fixed setup policy derived from booking attributes, ensuring required devices are on and others are off when no active flags are set.

## Possible Strategies
1. **Attribute Evaluation**: Since all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false, apply the default policy for inactive flags.
2. **Device State Determination**: 
   - Required devices: None (no attributes are true).
   - Non-required devices: All devices should be off.
3. **Policy Enforcement**: Compare initial device states (a, b, d, e on) with the target configuration (all devices off).
4. **Final Check**: Call `ready()` if the initial state already matches the target configuration.

## Retrieved Lessons
- **device-configuration-attribute-combination**: Use attribute-driven rules to determine device states. With no active flags, no devices should be required.
- **multi-select-mr08-r04**: When attributes are false, no devices are required, so initial states may need adjustment.
- **multi-select-mr08-r03**: If initial states don't match the target, adjust devices one at a time.

## Execution Checklist
- **Initial Check**: Confirm initial devices on: a, b, d, e.
- **Policy Check**: Determine if any devices should be on/off based on inactive flags (no attributes true).
- **Adjustment**: If initial state doesn't match target (all devices off), turn off devices a, b, d, e.
- **Final Action**: Call `ready()` when all required devices are on (none needed) and others are off.

## Cautions
- **Ambiguity**: Policy rules for inactive flags are implicit; assume no devices are required.
- **Initial State**: If the initial state matches the target, call `ready()` immediately.
- **Device Adjustment**: Turn off devices one at a time if necessary, using `set_device(device, false)`.
- **Calls Left**: Reserve one call to finalize with `ready()`.

Current observations and environment feedback always override this skill.