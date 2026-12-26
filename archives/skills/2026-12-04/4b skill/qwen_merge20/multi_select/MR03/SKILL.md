

```markdown
# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Check Booking Attributes**: Verify the current values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Apply Conditional Rules**: Use the following rules to determine which devices must be on or off.
3. **Set Devices Sequentially**: Use `set_device(device, on)` to toggle devices one at a time, ensuring each change aligns with the rules.
4. **Confirm Readiness**: Call `ready()` only when all required devices are on and all others are off. Reserve one call to finish.

---

## Conditional Rules

### 1. `breakout_groups` is true
- **Device `f` must be on** (confirmed by trajectory steps and reward).
- **Devices `d` and `x` must be off** (explicitly turned off in steps, reward 1 each).

### 2. `training` is true
- **Devices `e`, `f`, `y` must be on** (confirmed by trajectory steps and reward).
- **Devices `c` must be off** (explicitly turned off in steps, reward 1).

### 3. `presentation` is true
- **Device `x` must be on** (confirmed by trajectory steps and reward).
- **Devices `a`, `b`, `c`, `d` must be on** (confirmed by trajectory steps and reward).

### 4. `remote_attendees` is true
- **Devices `d`, `e`, `f`, `x` must be on** (confirmed by trajectory steps and reward).
- **Device `c` must be off** (explicitly turned off in steps, reward 1).

### 5. `large_meeting` is true
- **Devices `a`, `c`, `d`, `e` must be on** (confirmed by trajectory steps and reward).
- **Devices `b`, `f`, `x`, `y` must be off** (explicitly turned off in steps, reward 1).

### 6. `breakout_groups` and `large_meeting` are true
- **Devices `c`, `e`, `f` must be on** (confirmed by trajectory steps and reward).
- **Devices `d`, `x`, `y` must be off** (explicitly turned off in steps, reward 1).

### 7. `training` and `breakout_groups` are true
- **Devices `a`, `b`, `d`, `e`, `f` must be on** (confirmed by trajectory steps and reward).
- **Devices `c`, `x`, `y` must be off** (explicitly turned off in steps, reward 1).

### 8. `presentation` and `remote_attendees` are true
- **Devices `a`, `b`, `c`, `d` must be on** (confirmed by trajectory steps and reward).
- **Devices `e`, `f`, `x`, `y` must be off** (explicitly turned off in steps, reward 1).

---

## Unresolved Cases

1. **Devices `a` and `b`**:
   - Remain on in multiple trajectories but lack explicit attribute linkage. They may be always on or required by untested attributes (e.g., `training` or `presentation`).

2. **Device `y`**:
   - Confirmed off in scenarios with `training` and `breakout_groups` (R03, R04), but its on/off state in other contexts (e.g., `presentation` and `remote_attendees`) is unresolved.

3. **Device `c`**:
   - Confirmed off in scenarios with `training` and `breakout_groups` (R03, R04), but its on/off state in other contexts (e.g., `large_meeting` or `presentation`) is unresolved.

4. **Device `d`**:
   - Confirmed on in scenarios with `breakout_groups`, `large_meeting`, and `training`, but its on/off state in other contexts (e.g., `presentation` or `remote_attendees`) is unresolved.

5. **Device `x`**:
   - Confirmed on in scenarios with `presentation` and `remote_attendees`, but off in scenarios with `breakout_groups` and `training`. Its state in other contexts is unresolved.

---

## Policy Notes
- Devices are required based on **at most two attributes**. Overlapping conditions may require prioritizing attributes (e.g., `training` overrides `breakout_groups` in some cases).
- **Failed submissions** are evidence against the observed case only. For example, turning `x` off when `presentation` is true led to task failure, confirming `x` must be on.
- **Always-on devices** (e.g., `a`, `b`) may exist independently of attributes, but their inclusion is untested in some cases.

---

## Final Check
Call `ready()` only when:
- All required devices are on (as per rules).
- All other devices are off (as per rules).
- The final on-list matches the target state (confirmed by trajectory steps).
```