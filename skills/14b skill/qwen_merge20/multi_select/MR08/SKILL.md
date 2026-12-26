

# Skill: Device Configuration for Booking Based on Attributes

## Application Procedure
1. **Assess the booking attributes**: Determine the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` from the request.
2. **Enable devices conditionally**:
   - Enable each required device **one at a time** using `enable_device(device)`.
   - Confirm the room is ready using `ready()` **only once** when all required devices are enabled.
3. **Avoid enabling unnecessary devices**:
   - Do not enable devices unless explicitly required by the attributes or confirmed by the policy.
   - Repeating or invalid calls consume turns and risk failure.

---

## Conditional Rules

### Required Devices
| Device | Condition | Notes |
|--------|-----------|-------|
| **a (Main lighting)** | `large_meeting = true` | Likely always required for large meetings; some sources suggest it may be universally required, but this is unconfirmed. |
| **b (Door occupancy sign)** | `large_meeting = true` | Required for large meetings. May also be used in other contexts (e.g., training), but this is untested. |
| **c (Projector)** | `presentation = true` | Required for presentations. Not needed if `presentation = false`. |
| **d (Video conferencing terminal)** | `remote_attendees = true` | Required for remote attendees. **Exception**: Enabled in R20 even when `remote_attendees = false` and `training = true`, suggesting training may override this rule. |
| **e (Lectern amplification)** | `training = true` **or** `presentation = true` | Required for training sessions or presentations. |
| **f (Shared whiteboard link)** | `breakout_groups = true` | Required for breakout groups. Not needed if `breakout_groups = false`. |

### Excluded Devices
| Device | Condition | Notes |
|--------|-----------|-------|
| **x (Background music)** | Always excluded | No evidence supports its necessity in any observed case. |
| **y (Decorative lights)** | Always excluded | Not required in any tested scenario. |

---

## Unresolved Cases
1. **Main lighting (a)**:
   - Is it required for all meetings (not just large ones)? Sources conflict on this.
2. **Door occupancy sign (b)**:
   - Required only for `large_meeting = true`? Or also for training or other attributes?
3. **Video conferencing terminal (d)**:
   - Required for `training = true` even if `remote_attendees = false` (as in R20)? This is an untested exception.
4. **Lectern amplification (e)**:
   - Required for training sessions regardless of `presentation = false` (as in R15)? Or only if `presentation = true`?
5. **Shared whiteboard link (f)**:
   - Required for other attributes besides `breakout_groups = true`? Untested.

---

## Policy Notes
- **Device inclusion is strict**: Missing or extra devices in the final on-list cause failure.
- **Reward behavior**: Only the first valid enable for a required device earns a reward. Repeats or invalid calls earn 0.
- **Policy deviations**: Some rules (e.g., `d` for training without remote attendees) may not align with surface logic but are supported by specific episodes.

---

## Example Scenarios
### Scenario 1: Training with Remote Attendees and Breakout Groups
- **Attributes**: `training = true`, `remote_attendees = true`, `breakout_groups = true`
- **Required Devices**: `a`, `b`, `d`, `e`, `f`
- **Excluded Devices**: `c`, `x`, `y`

### Scenario 2: Large Meeting with Presentation
- **Attributes**: `large_meeting = true`, `presentation = true`
- **Required Devices**: `a`, `b`, `c`, `e`
- **Excluded Devices**: `d`, `f`, `x`, `y`

### Scenario 3: Small Training Session with No Remote Attendees
- **Attributes**: `training = true`, `remote_attendees = false`, `breakout_groups = false`
- **Required Devices**: `a`, `e`
- **Excluded Devices**: `b`, `c`, `d`, `f`, `x`, `y`

---

## Final Notes
- **Single episode limitations**: Rules are provisional and based on observed data. Further testing is needed for generalization.
- **Policy consistency**: Conflicts (e.g., `d` in R20) suggest the policy may prioritize training over remote_attendees, but this is not confirmed.