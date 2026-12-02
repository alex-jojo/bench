# Room Setup for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes for large meetings, ensuring required devices are on and others are off.

## Possible Strategies
1. Apply the device configuration policy based on `large_meeting=true` attribute
2. Verify current device states against target configuration
3. Adjust devices that are in incorrect states
4. Confirm room readiness when all requirements are met

## Retrieved Lessons
- **Device Configuration Policy**: 
  - `large_meeting=true` → device `e` must be **on**
  - Other devices not explicitly required by attributes must be **off**
- **Large Meeting Setup Guidelines**: 
  - Devices `a, b, c, e` should be **on** (confirmed in R09)
  - Devices `d` and `x` should be **off**
- **Device State Enforcement**: 
  - Only devices explicitly required by attributes should remain **on**
  - All other devices must be **off** unless specified by another attribute

## Execution Checklist
1. **Verify `large_meeting` attribute**: Confirm it is true
2. **Check device `e`**: 
   - If off → call `set_device("e", true)`
   - If already on → skip
3. **Check devices `c`, `f`, `y`**: 
   - If on → call `set_device("c", false)`, `set_device("f", false)`, `set_device("y", false)`
4. **Confirm all required devices are on**:
   - `e` must be on
   - No other devices should be on
5. **Call `ready()`** when all devices match the target state

## Cautions
- This policy assumes no other attributes (presentation, remote_attendees, etc.) are active
- If devices `a`, `b`, or `d` are found on, they should be turned off unless explicitly required by other attributes
- Always verify final device list matches the target state derived from booking attributes
- If initial state already matches target, call `ready()` immediately
Current observations and environment feedback always override this skill.