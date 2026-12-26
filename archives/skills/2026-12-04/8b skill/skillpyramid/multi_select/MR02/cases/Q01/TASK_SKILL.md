# Room Setup Policy Enforcement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes using a fixed policy that maps attributes to device states, ensuring all required devices are on and others are off.

## Possible Strategies
1. Evaluate booking attributes to determine device requirements
2. Compare current device states with target states from policy
3. Adjust switches for devices in incorrect states
4. Confirm room readiness when all requirements are met

## Retrieved Lessons
- **device-configuration-policy**: No attributes are true, so no devices should be required. All devices must be off.
- **multi-select-mr02-r09**: Large meetings require specific devices, but this booking has `large_meeting=false`.
- **multi-select-mr02-r20**: Training and presentation attributes influence device states, but they are false here.

## Execution Checklist
- **Initial State**: Devices `a`, `b`, `d`, `e` are on; others are off.
- **Target State**: All devices must be off since no attributes are true.
- **Actions**:
  - Call `set_device("a", false)`
  - Call `set_device("b", false)`
  - Call `set_device("d", false)`
  - Call `set_device("e", false)`
- **Final Check**: Call `ready()` when all devices are off.

## Cautions
- Assumes no default device states; all devices must be explicitly turned off.
- No attributes are true, so no devices should be required.
- Verify all devices are off before calling `ready()`.
Current observations and environment feedback always override this skill.