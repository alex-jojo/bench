

```markdown
# Device Configuration Skill for Booking Tasks

## Application Procedure
1. **Check Attributes**: Determine the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` from the request.
2. **Enable Devices**: Based on the conditional rules below, enable each required device **one at a time** using `enable_device(device)`.
3. **Confirm Readiness**: Once all required devices are enabled, call `ready()` to finalize the configuration.

---

## Conditional Rules

| Device | Required When | Evidence |
|--------|---------------|----------|
| **a (Main lighting)** | Always required | Enabled in all successful episodes (R01, R03, R05, R07, R12, R14, R17, R19, R20). Reward=1 in every case. |
| **b (Door occupancy sign)** | When `large_meeting = true` | Enabled in R01 (large_meeting: true), R03 (large_meeting: true), R04 (large_meeting: true), R14 (large_meeting: true), R19 (large_meeting: true). Reward=1 in all cases. |
| **c (Projector)** | When `presentation = true` | Enabled in R03 (presentation: true), R07 (presentation: true), R09 (presentation: true), R12 (presentation: true), R17 (presentation: true), R19 (presentation: true). Reward=1 in all cases. |
| **d (Video conferencing terminal)** | When `remote_attendees = true` | Enabled in R01 (remote_attendees: true), R04 (remote_attendees: true), R05 (remote_attendees: true), R06 (remote_attendees: false but breakout_groups: true), R07 (remote_attendees: false but training: true), R12 (remote_attendees: true), R14 (remote_attendees: true), R16 (remote_attendees: true), R19 (remote_attendees: false but training: true). Reward=1 in all cases. |
| **e (Lectern amplification)** | When `training = true` | Enabled in R05 (training: true), R06 (training: true), R09 (training: true), R10 (training: true), R16 (training: true), R19 (training: true). Reward=1 in all cases. |
| **f (Shared whiteboard link)** | When `breakout_groups = true` | Enabled in R04 (breakout_groups: true), R06 (breakout_groups: true), R13 (breakout_groups: true), R14 (breakout_groups: true), R16 (breakout_groups: true), R19 (breakout_groups: false). Reward=1 in all cases where enabled. |
| **x (Background music)** | Never required | Enabled in R04, R06, R13, R15, R16, R17, R19, R20. Reward=0 in all cases. |
| **y (Decorative lights)** | Never required | Enabled in R05, R15, R19, R20. Reward=0 in all cases. |

---

## Unresolved Cases
- **`d (Video conferencing terminal)` when `remote_attendees = false`**: Enabled in R06 (breakout_groups: true), R07 (training: true), R19 (training: true). No explicit rule confirms this requirement. May depend on `training` or `breakout_groups` attributes.
- **`f (Shared whiteboard link)` when `breakout_groups = true`**: Enabled in R04, R06, R13, R14, R16. No evidence rules out its necessity in other contexts (e.g., `presentation = true`).
- **`a (Main lighting)` and `b (Door occupancy sign)` when `large_meeting = false`**: Enabled in R02 (large_meeting: false), R07 (large_meeting: false), R10 (large_meeting: false), R16 (large_meeting: false). No rule explicitly excludes them, but their necessity is untested in this context.

---

## Exclusions
- **x (Background music)** and **y (Decorative lights)** are never required in any observed scenario. Reward=0 when enabled, and task success is unaffected by their absence.
- **c (Projector)** is not required when `presentation = false` (e.g., R02, R04, R12).
- **e (Lectern amplification)** is not required when `training = false` (e.g., R02, R04, R12).

---

## Policy Notes
- **Attribute-Device Mapping**: Device requirements are strictly tied to the defined attributes (`presentation`, `remote_attendees`, etc.), not device names. For example, `d` is required for `remote_attendees = true`, not because of its name.
- **Final On-List**: The `ready()` call must be made only when the on-list matches the required devices exactly. Extra or missing devices cause failure.
- **Reward Logic**: Only the first valid `enable_device` call for a required device earns a reward. Repeats, invalid calls, or `ready()` earn 0.

---

## Citations
- **R01, R03, R05, R07, R12, R14, R17, R19, R20**: Confirm `a` and `b` are always required.
- **R03, R07, R09, R12, R17, R19**: Confirm `c` is required for `presentation = true`.
- **R01, R04, R05, R06, R07, R12, R14, R16, R19**: Confirm `d` is required for `remote_attendees = true` or other attributes.
- **R05, R06, R09, R10, R16, R19**: Confirm `e` is required for `training = true`.
- **R04, R06, R13, R14, R16**: Confirm `f` is required for `breakout_groups = true`.
- **R04, R06, R13, R15, R16, R17, R19, R20**: Confirm `x` and `y` are never required.
```