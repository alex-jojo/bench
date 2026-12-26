# Room Setup Policy Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes and initial device states, ensuring all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Determine required device states using the device configuration policy
3. Adjust devices from initial observation to target states
4. Confirm room readiness with ready() call

## Retrieved Lessons
- **Device Configuration Policy**: 
  - `training = true` → `a`, `b`, `c` must be on
  - `breakout_groups = true` → `d`, `x` must be off; `f`, `y` must be on
  - `large_meeting = true` → `e` must be on
  - `presentation = true` → `x` must be on
  - `remote_attendees = true` → `f`, `y` must be on
- **Provisional Rules**: 
  - When `presentation: true`, device `a` must be on (confirmed in R12)
  - When `training: true`, device `b` must be on (confirmed in R12)
  - When `large_meeting: false`, device `c` must be on (confirmed in R12)

## Execution Checklist
1. **Check presentation status**: 
   - If `presentation: true`, ensure device `x` is on. If off, call `set_device('x', true)`.
2. **Check large_meeting status**: 
   - If `large_meeting: false`, ensure device `c` is on. If off, call `set_device('c', true)`.
3. **Check training status**: 
   - If `training: true`, ensure devices `a`, `b`, `c` are on. If any are off, call `set_device(device, true)`.
4. **Check remote_attendees status**: 
   - If `remote_attendees: true`, ensure devices `f`, `y` are on. If any are off, call `set_device(device, true)`.
5. **Check breakout_groups status**: 
   - If `breakout_groups: true`, ensure devices `d`, `x` are off and `f`, `y` are on. If any are incorrect, call `set_device(device, false)` or `set_device(device, true)`.
6. **Verify non-required devices**: 
   - Ensure all devices not required by attributes are off. If any are on, call `set_device(device, false)`.
7. **Call ready()**: 
   - After all adjustments, call `ready()` to confirm room readiness.

## Cautions
- **Attribute Conflicts**: Overlapping rules (e.g., `training` and `breakout_groups`) must be resolved by prioritizing explicit attribute-override rules.
- **Initial State Accuracy**: Ensure initial observation matches the device catalog. Discrepancies may require manual verification.
- **Call Limit**: Reserve one call for the final `ready()` action. Avoid unnecessary toggles to preserve call limits.
- **Policy Scope**: This skill applies only to the specific booking attributes in the current observation. Other scenarios require separate rules.

Current observations and environment feedback always override this skill.