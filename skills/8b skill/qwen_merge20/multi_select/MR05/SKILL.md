

```markdown
# Room Setup Skill for MR05

## Application Procedure
1. **Check all booking attributes** (`breakout_groups`, `training`, `remote_attendees`, `large_meeting`, `presentation`) from the observation.
2. **Apply conditional rules** sequentially to determine device states. If a device is already in the correct state, skip it. If it's incorrect, use `set_device` to toggle it.
3. **Call `ready()`** only when all required devices are on and others are off. If the initial state matches the target, call `ready` immediately.

## Conditional Rules
### Device 'a'
- **On** if `breakout_groups` is true **and** `training` is false.
- **Off** if `training` is true **and** `breakout_groups` is true.
- **On** if `training` is true **and** `remote_attendees` is true.
- **On** if `presentation` is true **and** `remote_attendees` is true.

### Device 'b'
- **On** if `breakout_groups` is true.
- **On** if `large_meeting` is true.
- **Unresolved** if `training` is true **and** `breakout_groups` is true (no evidence confirms its state).

### Device 'c'
- **On** if `training` is true.
- **On** if `large_meeting` is true.
- **On** if `presentation` is true **and** `remote_attendees` is true.

### Device 'd'
- **On** if `remote_attendees` is true.
- **Off** if `large_meeting` is true.
- **Off** if `breakout_groups` is true.
- **Off** if `training` is true **and** `breakout_groups` is true.

### Device 'e'
- **On** if `training` is true.
- **On** if `presentation` is true.
- **Off** if `breakout_groups` is false.
- **Off** if `large_meeting` is true.

### Device 'f'
- **Off** if `large_meeting` is true.
- **Off** if `training` is true **and** `breakout_groups` is true.
- **On** if `remote_attendees` is true.
- **Off** if `breakout_groups` is false.

### Device 'x'
- **On** if `remote_attendees` is true.
- **Off** if `large_meeting` is true.
- **Off** if `breakout_groups` is true.
- **Off** if `training` is true.

### Device 'y'
- **Off** if `large_meeting` is true.
- **Off** if `breakout_groups` is true.
- **Off** if `training` is true.
- **On** if `training` is true **and** `breakout_groups` is false (unconfirmed, led to task failure in R02).

## Unresolved Cases
1. **Device 'b'** state when `training` and `breakout_groups` are both true: No evidence confirms its required state. May be always on or dependent on other attributes.
2. **Device 'e'** when `large_meeting` is true: R19 shows it was on, conflicting with the rule to turn it off. May depend on untested factors.
3. **Device 'y'** when `training` is true: R02 shows it was on, but the task failed. May require additional rules or exceptions.
4. **Device 'c'** when `training` is true: R19 shows it was on, but no explicit rule ties it to `training` alone. May depend on other attributes.
5. **Device 'd'** when `training` is true: R02 shows it was off, but R19 shows it was on. Conflicting rules based on attributes.

## Limitations
- Rules are derived from historical episodes and may not generalize to all scenarios.
- Conflicts between rules (e.g., `breakout_groups` vs. `training`) are resolved based on observed conditions, but exceptions may exist.
- Task failure in R02 suggests untested dependencies (e.g., device 'b' or 'y') may affect outcomes.
```