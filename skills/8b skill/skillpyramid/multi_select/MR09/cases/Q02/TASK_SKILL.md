# Meeting Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting rooms based on presentation requirements and device states, ensuring all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (presentation, remote_attendees, etc.)
2. Identify required devices based on policy rules
3. Compare with current device states
4. Adjust devices to target states
5. Confirm room readiness

## Retrieved Lessons
- **Device 'a' is required when `presentation` is true** (from multi-select-mr09-r20)
- **Devices 'b', 'd', and 'f' are always required** (from multi-select-mr09-r20)
- **Devices not required should be off** (from general policy)
- **Device 'x' must be off when `breakout_groups` is true** (from multi-select-mr09-r20)

## Execution Checklist
1. **Check if `presentation` is true**: 
   - If true, ensure device 'a' is on (already on in initial state)
2. **Verify always-required devices**:
   - Ensure devices 'b', 'd', and 'f' are on
   - If 'f' is off, call `set_device('f', true)`
3. **Turn off non-required devices**:
   - If device 'e' is on (as in initial state), call `set_device('e', false)`
4. **Confirm all required devices are on**:
   - Verify 'a', 'b', 'd', 'f' are on
   - Ensure all other devices are off
5. **Call `ready()`** when all conditions are met

## Cautions
- Assumes fixed policy rules; requires accurate device catalog mapping
- If 'e' or other devices are required under different attributes, adjust accordingly
- Verify device states after each adjustment to avoid redundant actions
- If 'x' is present, ensure it's off when `breakout_groups` is true (though not required here)

Current observations and environment feedback always override this skill.