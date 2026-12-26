

```markdown
# Device Configuration Skill for Booking Setup

## Application Procedure

1. **Evaluate Attributes**: Check the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` from the request.
2. **Enable Devices**:
   - Enable one device at a time using `enable_device(device_id)`.
   - Only enable devices confirmed by the rules below.
3. **Confirm Readiness**: Once all required devices are enabled, call `ready()` to finalize the setup.
4. **Validation**: Ensure the on-list contains **exactly** the required devices. Extra or missing devices cause failure.

---

## Conditional Rules

| Device | Required When | Notes |
|--------|----------------|-------|
| **a (Main lighting)** | Always required | Confirmed in multiple episodes (e.g., R01, R05, R13). No exceptions observed. |
| **b (Door occupancy sign)** | `large_meeting = true` | Required for large groups (R01, R04, R18). Not needed for small meetings. |
| **c (Projector)** | `presentation = true` | Required for presentations (R03, R06, R07). Not needed if `presentation = false`. |
| **d (Video conferencing terminal)** | `remote_attendees = true` | Required for remote participants (R02, R07, R14). Not needed if all attendees are in-person. |
| **e (Lectern amplification)** | `training = true` or `presentation = true` | Required for training or presentations (R03, R05, R19). Not needed if neither applies. |
| **f (Shared whiteboard link)** | `breakout_groups = true` | Required for breakout groups (R03, R07, R15). Not needed if groups stay together. |
| **x (Background music)** | Never required | Excluded in all tested episodes (R01, R04, R16). |
| **y (Decorative lights)** | Never required | Excluded in all tested episodes (R01, R04, R16). |

---

## Unresolved Cases

1. **Main Lighting (a)**: While always enabled in observed episodes, it is unclear if it is universally required or tied to untested attributes (e.g., `training = true` or `breakout_groups = true`). No evidence contradicts its universal necessity.
2. **Lectern Amplification (e)**: Required for `training = true` or `presentation = true`, but its necessity for `large_meeting = true` without `training` or `presentation` is untested.
3. **Shared Whiteboard Link (f)**: Required for `breakout_groups = true`, but its use in training sessions without breakout groups is unconfirmed (e.g., `training = true` and `breakout_groups = false`).
4. **Door Occupancy Sign (b)**: Required for `large_meeting = true`, but its use in `training = true` without `large_meeting` is untested.
5. **Projector (c)**: Required for `presentation = true`, but its use in `training = true` without a presentation is unconfirmed.

---

## Excluded Possibilities

- **Video conferencing terminal (d)** is not required when `remote_attendees = false` (R01, R15).
- **Projector (c)** is not required when `presentation = false` (R15, R19).
- **Shared whiteboard link (f)** is not required when `breakout_groups = false` (R10, R19).
- **Background music (x)** and **decorative lights (y)** are never required in any tested scenario (R01, R04, R16).
```