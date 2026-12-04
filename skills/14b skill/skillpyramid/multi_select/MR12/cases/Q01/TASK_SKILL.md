# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional device configuration for meeting rooms based on booking attributes when no flags are active

## Possible Strategies
1. Evaluate booking attributes to determine required device states
2. Turn off all non-required devices when no attributes are active
3. Confirm readiness when all devices match target state

## Retrieved Lessons
- From "conditional-device-configuration": Device states depend on booking attributes, with up to two attributes influencing each device
- From "multi-select-mr12-r17": When no attributes are active, initial device states may need adjustment
- From "multi-select-mr12-r20": When no attributes are active, devices should be in their base state (typically off unless required)

## Execution Checklist
1. Verify current booking attributes (all false in this case)
2. Determine if any devices are required when all attributes are false
3. Turn off all devices that are not required (a, b, d, e in this case)
4. Confirm all devices are off
5. Call `ready()` to confirm room readiness

## Cautions
- Assumes base state is all devices off when no attributes are active
- Requires explicit knowledge of device requirements for different attribute combinations
- May need to verify if any devices are always-on by policy

Current observations and environment feedback always override this skill.