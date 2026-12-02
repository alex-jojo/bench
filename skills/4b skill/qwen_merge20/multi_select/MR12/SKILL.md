

```markdown
# Skill: Setup Room for Booking

## Application Procedure
1. **Check Booking Attributes**: Verify the current values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Apply Conditional Rules**: Set devices based on the attributes and their interactions. Use the following rules to determine which devices should be on or off.
3. **Call `ready()`**: Once all required devices are on and others are off, call `ready()` to confirm the room is ready.

## Conditional Rules

### Devices to Turn On
- **If `breakout_groups` is true**:
  - **a**, **b**, **f** must be on.
  - **d**, **x** must be off.
- **If `presentation` is true**:
  - **a** must be on.
- **If `training` is true**:
  - **a**, **b**, **c** must be on.
- **If `large_meeting` is true**:
  - **a**, **b**, **d**, **e** must be on.
- **If `remote_attendees` is true**:
  - **c** must be on.
- **If `training` and `large_meeting` are both true**:
  - **a**, **b**, **d**, **e** must be on.
- **If `training` and `breakout_groups` are both true**:
  - **a**, **b**, **f** must be on.
- **If `presentation` and `large_meeting` are both true**:
  - **a**, **b**, **c**, **e** must be on.
- **If `training` and `remote_attendees` are both true**:
  - **a**, **b**, **c** must be on.
- **If `presentation` and `remote_attendees` are both true**:
  - **a**, **b** must be on.

### Devices to Turn Off
- **If `breakout_groups` is true**:
  - **d**, **x** must be off.
- **If `training` is false**:
  - **f**, **x**, **y** must be off.
- **If `presentation` is false**:
  - **a** must be off.
- **If `remote_attendees` is false**:
  - **c** must be off.
- **If `large_meeting` is false**:
  - **d**, **x** must be off.
- **If `breakout_groups` is false**:
  - **d**, **x** must be off.
- **If `large_meeting` is false and `breakout_groups` is false**:
  - **d**, **x** must be off.

### Special Cases
- **Device `d`**:
  - Always on if `large_meeting` is true.
  - Always off if `large_meeting` is false and `breakout_groups` is false.
- **Device `x`**:
  - Always off if `breakout_groups` is true.
  - Always off if `large_meeting` is false and `breakout_groups` is false.
- **Device `y`**:
  - Always off unless explicitly required by an attribute (e.g., `training` or `presentation`), but no attribute directly ties it to the current booking.
- **Device `f`**:
  - Always off unless explicitly required by an attribute (e.g., `training` or `breakout_groups`), but no attribute directly ties it to the current booking.

## Unresolved Cases
- **Device `c`**:
  - Its status is untested in some scenarios. It may be on or off depending on unobserved attributes.
- **Device `d`**:
  - Its status is sometimes ambiguous. It may be on for `large_meeting` but off for other conditions.
- **Device `x`**:
  - Its status is sometimes ambiguous. It may be off for `breakout_groups` but on for other conditions.
- **Device `y`**:
  - No attribute directly ties it to the current booking, so its status remains unresolved.
- **Device `f`**:
  - No attribute directly ties it to the current booking, so its status remains unresolved.

## Policy Notes
- Devices are required according to at most two attributes (e.g., `a` for `training` and `presentation`).
- If a device is required by two attributes, it must be on.
- If a device is not required by any attribute, it must be off.
- Conflicts between attributes are resolved by checking which attribute takes precedence based on the booking's specific conditions.
```