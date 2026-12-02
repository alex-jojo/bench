

# Room Setup Skill for MR08

## Application Procedure
1. **Initialize** the room with the current on-list of devices.
2. **Iterate through** each device and apply the conditional rules based on the booking attributes.
3. **Set each device** one at a time using `set_device(device, on)` if the rule specifies it should be on. If the rule specifies it should be off, turn it off.
4. **Call `ready()`** when all required devices are on and others are off. If the initial state matches the target, call `ready()` immediately.

## Conditional Rules

### Device 'a'
- **On** if any of the following are true:
  - `remote_attendees` is true (R05, R10, R16)
  - `breakout_groups` is true (R01, R02, R04, R06, R12, R13, R14, R16, R17)
  - `training` is true (R10, R12, R13, R14, R17)
  - `large_meeting` is true (R04, R06, R12, R16)
- **Unresolved**: No conflicts identified.

### Device 'b'
- **On** if any of the following are true:
  - `breakout_groups` is true (R01, R02, R04, R06, R12, R13, R14, R16, R17)
  - `training` is true (R10, R12, R13, R14, R17)
  - `remote_attendees` is true (R05, R10, R16)
  - `large_meeting` is true (R04, R06, R12, R16)
- **Unresolved**: No conflicts identified.

### Device 'c'
- **Off** if both `large_meeting` and `breakout_groups` are true (R02, R03, R06)
- **Unresolved**: No other rules apply in other cases.

### Device 'd'
- **On** if `large_meeting` is true (R02, R04, R05, R06, R10, R12, R16)
- **Off** if `breakout_groups` is true (R01, R02, R04, R06, R15)
- **Priority**: `large_meeting` overrides `breakout_groups` for this device (R04 conflict resolved by prioritizing large_meeting).

### Device 'e'
- **On** if any of the following are true:
  - `remote_attendees` is true (R02, R04, R05, R06, R10, R12, R16)
  - `training` is true (R10, R12, R13, R14, R17)
  - `large_meeting` is true (R02, R04, R05, R06, R12, R16)
- **Unresolved**: No conflicts identified.

### Device 'f'
- **On** if `breakout_groups` is true (R01, R04, R15)
- **Off** if both `remote_attendees` and `large_meeting` are true (R05)
- **Priority**: `remote_attendees` and `large_meeting` override `breakout_groups` for this device (R05 conflict resolved by prioritizing remote_attendees and large_meeting).

### Device 'x'
- **Off** if `breakout_groups` is true (R01, R02, R06, R15)
- **Unresolved**: No other rules apply in other cases.

### Device 'y'
- **Off** if `breakout_groups` is true (R02, R04, R10, R12, R15)
- **Off** if both `training` and `remote_attendees` are true (R10, R12)
- **Unresolved**: No other rules apply in other cases.

## Unresolved Cases
- **Device 'c'**: No clear rule for when `large_meeting` or `breakout_groups` are false.
- **Device 'x'**: No rule for when `breakout_groups` is false.
- **Device 'y'**: No rule for when `breakout_groups` or `training`/`remote_attendees` are false.
- **Device 'f'**: Conflict in R05 between `breakout_groups` and `remote_attendees`/`large_meeting` resolved by prioritizing the latter, but this may not generalize.
- **Device 'd'**: Conflict in R04 between `breakout_groups` and `large_meeting` resolved by prioritizing large_meeting, but this may not generalize.

## Notes
- **Priority Rules**: 
  - `large_meeting` overrides `breakout_groups` for device 'd'.
  - `remote_attendees` and `large_meeting` override `breakout_groups` for device 'f'.
- **Generalization**: Rules are based on observed cases and may not apply universally. Additional testing is required for untested attribute combinations.