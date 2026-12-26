

```markdown
# Room Setup Skill for MR12

## Application Procedure
1. **Analyze Booking Attributes**: Identify the current values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Determine Required Device States**: Apply the conditional rules below to decide whether each device should be on or off.
3. **Modify Devices Incrementally**: Use `set_device(device, on)` for each device that needs to change state. Confirm changes with `ready()` only when all required devices are in the correct state.
4. **Final Confirmation**: Call `ready()` when all required devices are on and all others are off. If the initial state matches the target, call `ready()` immediately.

---

## Conditional Rules for Device States

### Breakout Groups (breakout_groups = true)
- **Device f** must be **on** (R01, R04, R05, R14).
- **Devices d and x** must be **off** (R01, R04, R05, R14).
- **Device y** must be **off** (R07, R11, R14).
- **Devices a and b** must be **on** if `training` is also true (R04, R05).
- **Devices d and x** must be **on** if `large_meeting` is also true (R15).

### Remote Attendees (remote_attendees = true)
- **Device x** must be **off** (R02).
- **Device a** must be **on** (R14).
- **Devices b and d** must be **on** if `training` is also true (R07).

### Training (training = true)
- **Device c** must be **on** (R02, R12, R19).
- **Device f** must be **on** if `breakout_groups` is also true (R04, R05).
- **Device a** must be **on** if `breakout_groups` is also true (R19).

### Presentation (presentation = true)
- **Devices a, b, c, d** must be **on** if `remote_attendees` is also true (R16).
- **Devices a, b, c, e** must be **on** if `large_meeting` is also true (R09).

### Large Meeting (large_meeting = true)
- **Devices a, b, c, e** must be **on** if `presentation` is also true (R09).
- **Devices d, f, x** must be **on** if `breakout_groups` is also true (R15).

---

## Excluded Cases
- **Device x** must be **off** when `remote_attendees` is true (R02, R07, R14).
- **Device y** must be **off** when `breakout_groups` is true (R07, R11, R14).
- **Devices d and x** must be **on** when both `breakout_groups` and `large_meeting` are true (R15).

---

## Unresolved Cases
- **Device e**'s state is ambiguous in `breakout_groups` + `large_meeting` scenarios (R03, R15).
- **Device a** may be required for `presentation` alone (R09, R16) or `remote_attendees` alone (R14).
- **Device f**'s dependency on `training` or `large_meeting` is untested (R10, R19).

---

## Policy Constraints
- Each device's state depends on **at most two attributes** (e.g., `breakout_groups` + `training`).
- Conflicts between rules are resolved by **attribute precedence** (e.g., `breakout_groups` overrides `large_meeting` for d/x in R15).
- If multiple rules apply, **combine them** (e.g., `breakout_groups` + `training` requires a, b, f on).

---

## Example: Breakout Groups + Training
If `breakout_groups = true` and `training = true`:
- Turn on **a, b, f**.
- Turn off **d, x, y**.
- Leave **c** on (from `training` rule).
- Confirm with `ready()` when all required devices are on and others off.
```

### Notes
- This skill is **provisional** and derived from 20 episodes. Conflicts and unresolved cases (e.g., device e in `breakout_groups` + `large_meeting`) require further testing.
- The final `ready()` call must be made only when **all required devices are on** and **all others are off**, regardless of initial state.