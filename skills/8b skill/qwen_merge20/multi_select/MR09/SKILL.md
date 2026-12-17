

```markdown
# Device Requirements for Meeting Booking

## Application Procedure
1. **Enable devices based on the following rules**, one at a time.
2. **Call `ready()`** only after enabling all required devices.
3. **Do not enable** devices not explicitly required by the conditions.
4. **Confirm success** when the final on-list matches the required devices.

## Conditional Rules
- **Main lighting (a)** is **always required**. Enable it first.
- **Door occupancy sign (b)** is required if:
  - `large_meeting = true` (confirmed in R01, R03, R14)
  - `training = true` (confirmed in R05, R15, R18)
- **Video conferencing terminal (d)** is required if:
  - `remote_attendees = true` (confirmed in R01, R04, R10)
- **Projector (c)** is required if:
  - `presentation = true` (confirmed in R03, R07, R11)
- **Shared whiteboard link (f)** is required if:
  - `breakout_groups = true` (confirmed in R04, R13, R15)
- **Lectern amplification (e)** is required if:
  - `training = true` (confirmed in R05, R15, R18)
- **Background music (x)** and **decorative lights (y)** are **never required** (no evidence supports their inclusion).

## Unresolved Cases
1. **Door occupancy sign (b)**: While required for `large_meeting` and `training`, its necessity in small meetings with breakout groups (R02) is ambiguous. The policy does not explicitly tie it to `breakout_groups`.
2. **Lectern amplification (e)**: Required for `training` in all confirmed cases, but its necessity in non-training scenarios (e.g., presentations) is untested.
3. **Main lighting (a)**: Always enabled in all successful trajectories, but the policy does not explicitly link it to any attribute. It may be a universal requirement.
4. **Video conferencing terminal (d)**: Required for `remote_attendees`, but its inclusion in non-remote scenarios (e.g., R19) is untested and may depend on hybrid attendance.
5. **Projector (c)**: Required for `presentation`, but its necessity in non-presentation contexts (e.g., R02) is unresolved.

## Excluded Possibilities
- **Shared whiteboard link (f)**: Not required if `breakout_groups = false` (confirmed in R02, R03).
- **Projector (c)**: Not required if `presentation = false` (confirmed in R01, R02).
- **Lectern amplification (e)**: Not required if `training = false` (confirmed in R01, R02).
- **Background music (x)** and **decorative lights (y)**: Never required in any observed case.

## Notes
- **Conflicts**: Rules for `door occupancy sign (b)` and `lectern amplification (e)` apply to distinct conditions (`large_meeting` vs. `training`). These are not mutually exclusive.
- **Policy**: Devices are evaluated based on attributes, not names. Always prioritize attribute-based rules over device names.
- **Unresolved**: Some devices (e.g., `b`, `e`) may have overlapping conditions. Further testing is required to resolve ambiguities.
```