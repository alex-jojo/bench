

```markdown
# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Evaluate Booking Attributes**: Check the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Apply Conditional Rules**: Set devices based on the attributes using the following rules. Each device is required by at most two attributes.
3. **Verify Final State**: Call `ready()` only when all required devices are on and others are off. If the starting state matches the target, call `ready()` immediately.

## Conditional Rules

### Devices Required by Attributes
- **`breakout_groups` is true** → Devices **a**, **b** must be on. Other devices are off unless required by other attributes.
- **`training` is true** → Device **e** must be on.
- **`remote_attendees` is true** → Device **d** must be on.
- **`large_meeting` is true** → Devices **a**, **b**, **c**, **e** must be on.
- **`presentation` is true** → Devices **a**, **c**, **e**, **f** must be on.
- **`breakout_groups` and `large_meeting` are both true** → Devices **f**, **y** must be on.
- **`remote_attendees` and `large_meeting` are both true** → Device **d** must be on.
- **`presentation` and `remote_attendees` are both true** → Devices **a**, **c**, **e**, **f** must be on.

### Devices Excluded by Attributes
- **`breakout_groups` is false** → Devices **d**, **x**, **y** must be off.
- **`large_meeting` is false** → Devices **d**, **x**, **y** must be off.
- **`training` is false** → Device **e** must be off.
- **`remote_attendees` is false** → Device **d** must be off.
- **`presentation` is false** → Devices **a**, **c**, **e**, **f** must be off.

### Special Cases
- **`training` and `large_meeting` are both true** → Devices **a**, **b**, **c**, **e** must be on.
- **`training` and `remote_attendees` are both true** → Devices **a**, **b**, **c**, **e** must be on.
- **`presentation` and `remote_attendees` are both true** → Devices **a**, **c**, **e**, **f** must be on.
- **`breakout_groups` is true and `large_meeting` is true** → Devices **a**, **b**, **c**, **e**, **f**, **y** must be on.

## Unresolved Cases
1. **Device `f`**: Conflicting evidence exists. When `remote_attendees` is true, `f` is on (R05, R08, R10, R20). However, when `large_meeting` is true, `f` is off (R03, R08, R15). The policy allows devices to be on by up to two attributes, but the exact combination for `f` remains untested.
2. **Device `x`**: Must be off when `breakout_groups` is false (R07, R11, R14). However, when `large_meeting` is true, `x` is on (R15). The policy does not explicitly link `x` to any attribute, leaving its status ambiguous.
3. **Device `y`**: Must be off when `breakout_groups` is false (R07, R11, R14). However, when `large_meeting` and `breakout_groups` are both true, `y` is on (R11). The policy does not clarify whether `y` is required by a combination of attributes.
4. **Device `c`**: Required by `large_meeting` (R03, R08, R15) and `presentation` (R09, R10, R15, R20). However, when `breakout_groups` is false, `c` may be on or off depending on other attributes, which is untested.

## Policy Notes
- Devices are required by at most two attributes. If a device is required by more than two attributes, it is considered a conflict and must be resolved by checking which attributes are true in the booking.
- If a device is initially on but should be off, it must be turned off. If it is initially off but should be on, it must be turned on.
- The final on-list must match the target state defined by the attributes. If the starting state already matches the target, call `ready()` immediately.

## Example Scenario
For a booking with `training: true`, `large_meeting: true`, `breakout_groups: true`, and `remote_attendees: true`:
- **Required Devices**: a, b, c, e, f, y (from `training`, `large_meeting`, `breakout_groups`, and `remote_attendees`).
- **Excluded Devices**: d, x (from `breakout_groups` and `large_meeting`).
- **Final On-List**: ["a", "b", "c", "e", "f", "y"].
```