

```markdown
# Room Setup Skill for MR09

## Application Procedure
1. **Check Booking Attributes**: Identify the current values of `breakout_groups`, `remote_attendees`, `training`, `large_meeting`, and `presentation`.
2. **Initialize Device States**: Start with the initial on-list from the booking observation.
3. **Apply Conditional Rules** in order of priority (see below) to determine required device states.
4. **Set Devices One at a Time**: Use `set_device(device, on)` to toggle devices. If a device is already in the correct state, skip it.
5. **Call `ready()`**: After all required devices are set, call `ready()` to confirm readiness. Ensure no device is left in an incorrect state.

---

## Conditional Rules

### Device a
- **On** if any of the following are true:
  - `breakout_groups` is true (R01, R03, R17)
  - `presentation` is true (R16, R17, R20)
  - `large_meeting` is true (R09, R17)
  - `remote_attendees` is true (R08, R17)
  - `training` is true (R20)
- **Off** otherwise (unless initial state is correct).

### Device b
- **On** if any of the following are true:
  - `breakout_groups` is true (R01, R03)
  - `large_meeting` is true (R04, R08, R17)
  - `remote_attendees` is true (R08)
  - `training` is true (R12, R18)
- **Off** otherwise (unless initial state is correct).

### Device c
- **On** if any of the following are true:
  - `training` is true (R12, R14, R18, R20)
  - `large_meeting` is false (R16)
  - `presentation` is true (R16)
  - `remote_attendees` is true (R14)
- **Off** otherwise (unless initial state is correct).

### Device d
- **On** if any of the following are true:
  - `large_meeting` is true (R04, R08, R09, R17)
  - `training` is true (R02, R06, R12, R14)
  - `breakout_groups` is true (R01, R03)
  - `remote_attendees` is true (R15)
- **Off** otherwise (unless initial state is correct).

### Device e
- **On** if any of the following are true:
  - `training` is true (R14, R18)
  - `large_meeting` is true (R07)
  - `remote_attendees` is true (R14)
- **Off** otherwise (unless initial state is correct).

### Device f
- **On** if any of the following are true:
  - `remote_attendees` is true (R02, R05, R10)
  - `breakout_groups` is true (R03, R05)
  - `large_meeting` is true (R11)
  - `training` is true (R02, R06, R12, R18, R20)
- **Off** otherwise (unless initial state is correct).

### Device x
- **On** if any of the following are true:
  - `remote_attendees` is true (R02, R05, R10)
  - `breakout_groups` is true (R02, R03, R13)
  - `training` is true (R02, R06, R20)
- **Off** otherwise (unless initial state is correct).

### Device y
- **On** if any of the following are true:
  - `breakout_groups` is true (R03, R11)
  - `large_meeting` is true (R11)
  - `training` is true (R12, R13, R18)
- **Off** otherwise (unless initial state is correct).

---

## Unresolved Cases

1. **Device y and `breakout_groups`**:
   - Conflicting rules: R03 (y must be on) vs. R13 (y must be off). This is unresolved; the state of y when `breakout_groups` is true is uncertain.

2. **Device x and `training`**:
   - R02 and R06 suggest x may be off when `training` is true, but R06’s reward 0 for enabling x implies ambiguity. No definitive rule for x under training.

3. **Device f and `training`**:
   - R02 and R06 confirm f must be on when `training` is true. No conflicting rules.

4. **Device d and `breakout_groups`**:
   - R01 (d off) vs. R03 (d off). Consistent; d is off when `breakout_groups` is true.

5. **Device e and `large_meeting`**:
   - R07 confirms e must be off when `large_meeting` is true. No conflicting rules.

6. **Device x and `presentation`**:
   - No explicit rules link x to `presentation`. Unresolved.

7. **Device y and `training`**:
   - R12 and R13 suggest y must be off when `training` is true. No conflicting rules.

---

## Notes
- **Priority Order**: Apply rules in the order listed above. If multiple conditions apply, prioritize based on the earliest rule that matches.
- **Initial State**: If a device is already in the correct state, no action is needed.
- **Unresolved Conflicts**: If a device’s state is uncertain due to conflicting rules, do not assume; leave it as per the initial state unless evidence from the trajectory indicates otherwise.
```