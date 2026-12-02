

# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Check all booking attributes** (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) to determine required device states.
2. **Iterate through each device** and apply the conditional rules based on attribute combinations.
3. **Set devices one at a time** using `set_device(device, on)` and verify the updated on-list.
4. **Call `ready()`** when all required devices are on and others are off. If the starting state matches the target, call `ready()` immediately.

## Conditional Rules
### Device `a` (Projector/Screen)
- **On** when:
  - `large_meeting` is true (R03, R15, R17, R18)
  - `presentation` and `remote_attendees` are true (R16, R20)
  - `training` and `breakout_groups` are true (R13, R19)
- **Off** only if explicitly required by conflicting rules (see Unresolved Cases).

### Device `b` (Screen/Visuals)
- **On** when:
  - `large_meeting` is true (R03, R15, R17, R18)
  - `breakout_groups` is true (R02, R05, R11, R13, R19)
  - `training` and `breakout_groups` are true (R13)
- **Off** when `remote_attendees` and `breakout_groups` are true (R06). **Conflict**: R05 and R06 disagree on `a`/`b` state for this condition.

### Device `c` (Audio/Visual)
- **On** when `training` is true (R14, R19)
- **Off** when `breakout_groups` is true (R11, R13, R19)

### Device `d` (Breakout Tools)
- **On** when:
  - `breakout_groups` is true (R02, R11, R17, R18)
  - `large_meeting` is true (R08, R15)
  - `remote_attendees` and `breakout_groups` are true (R05, R17, R18)

### Device `e` (Breakout Tools)
- **On** when:
  - `breakout_groups` is true (R03, R11, R18)
  - `large_meeting` is true (R15, R17)
- **Off** when `large_meeting` and `presentation` are true (R09)

### Device `f` (Lighting/AV)
- **On** when:
  - `training` is true (R02, R08, R10, R13, R19, R20)
  - `breakout_groups` is true (R01, R02, R11, R13, R19, R20)

### Device `x` (Remote System)
- **On** when `large_meeting` is true (R15, R19)
- **Off** when:
  - `remote_attendees` and `breakout_groups` are true (R06)
  - `training` is true (R10, R14)

### Device `y` (Remote System)
- **On** when `remote_attendees` is true (R16, R19)
- **Off** when `breakout_groups` is true (R11, R13, R19, R20)

## Unresolved Cases
1. **Conflict for `a`/`b`**: When `remote_attendees` and `breakout_groups` are both true, R05 states `a`/`b` should be on, while R06 states they should be off. No evidence resolves this conflict.
2. **Device `d`/`e` dependency**: R18 shows `d` and `e` are on for `large_meeting` and `remote_attendees`, but `task_success` is false. Unclear if additional devices are required.
3. **Device `f` exclusivity**: R04 and R08 suggest `f` is required when `training`, `breakout_groups`, or `large_meeting` are true, but no rule explicitly ties `f` to a single attribute.
4. **Device `y` conflict**: R19 requires `y` to be on for `remote_attendees` but off for `breakout_groups`. No evidence confirms priority between these conditions.

## Notes
- **Policy Limitation**: Each device is governed by at most two attributes (e.g., `training` and `breakout_groups` for `f`).
- **Default States**: Devices like `a` and `b` may always be on (R05, R13), but this is untested for all attribute combinations.
- **Task Failure**: If `task_success` is false, check for untested device dependencies or conflicting rules (e.g., `d`/`e` in R18).