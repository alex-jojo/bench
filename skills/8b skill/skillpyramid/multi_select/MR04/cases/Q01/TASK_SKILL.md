# Room Setup with Attribute-Based Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes and initial device states when no specific flags are active, ensuring required devices are on and others are off.

## Possible Strategies
1. Evaluate booking attributes to determine required device states
2. Compare current device states with target states derived from attributes
3. Adjust switches for devices in incorrect states
4. Confirm room readiness when all requirements are met

## Retrieved Lessons
- **Always-on devices**: Devices `a` and `d` are always required (from room-setup-training-breakout-groups)
- **Adjust initial states**: Device `e` should be off if initially on (from room-setup-training-breakout-groups)
- **Attribute policy**: Use up to two attributes per device (from set-device-states-by-attributes)

## Execution Checklist
1. **Verify initial state**: Confirm devices `a`, `b`, `d`, `e` are on (as per observation)
2. **Check requirements**:
   - Device `a` must remain on (always required)
   - Device `d` must remain on (always required)
   - Device `b` should be off (not required with no active flags)
   - Device `e` should be off (needs explicit adjustment)
3. **Execute adjustments**:
   - Call `set_device("b", false)` if currently on
   - Call `set_device("e", false)` if currently on
4. **Confirm completion**: Call `ready()` when all required devices are correctly configured

## Cautions
- Assumes devices `a` and `d` are always required when no attributes are active
- Device `b` and `e` may require explicit adjustment based on policy
- Verify device states after each adjustment
- Reserve one call to finish with `ready()`

Current observations and environment feedback always override this skill.