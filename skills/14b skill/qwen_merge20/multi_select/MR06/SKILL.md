

```markdown
# Device Setup Skill for Booking Configuration

## Application Procedure
1. **Evaluate Attributes**: Check the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` from the initial request.
2. **Enable Required Devices**:
   - Enable each device **one at a time** using `enable_device(device_id)`.
   - Only enable devices explicitly required by the conditions below.
3. **Confirm Readiness**: Use `ready()` **only once** when the on-list matches the required devices exactly.

---

## Conditional Rules

| Device | Required When | Evidence |
|--------|----------------|----------|
| **a (Main lighting)** | `large_meeting = true` | Enabled in R01, R03, R05, R13, R17 (confirmed for large groups). May be required unconditionally (R13, R14), but this is unresolved. |
| **b (Door occupancy sign)** | `large_meeting = true` | Enabled in R01, R03, R05, R17 (confirmed for large groups). May be required unconditionally (R13), but this is unresolved. |
| **c (Projector)** | `presentation = true` | Enabled in R01, R08, R13, R15 (confirmed for presentations). Not required when `presentation = false` (R03, R18). |
| **d (Video conferencing terminal)** | `remote_attendees = true` | Enabled in R01, R08, R15, R17 (confirmed for remote attendees). Not required when `remote_attendees = false` (R03, R18). |
| **e (Lectern amplification)** | `training = true` | Enabled in R08, R13, R15, R17 (confirmed for training sessions). Not required when `training = false` (R03, R05). |
| **f (Shared whiteboard link)** | `breakout_groups = true` | Enabled in R05, R12, R15, R17 (confirmed for breakout groups). Not required when `breakout_groups = false` (R01, R03). |
| **x (Background music)** | Never required | Excluded in all tested cases (R03, R04, R18). |
| **y (Decorative lights)** | Never required | Excluded in all tested cases (R03, R04, R18). |

---

## Unresolved Cases
1. **Main lighting (a)** and **door occupancy sign (b)**:  
   - Are they required unconditionally for all bookings, or only when `large_meeting = true`?  
   - Evidence suggests both are required for large meetings (R01, R03, R05), but R13 and R14 imply they might be always enabled.

2. **Lectern amplification (e)**:  
   - Is it required only for `training = true` (as in R08, R13), or could it also be needed for `presentation = true`?

3. **Shared whiteboard link (f)**:  
   - Could it be required for `training = true` or `presentation = true` in addition to `breakout_groups = true`? (Unconfirmed in R16, R17.)

4. **Device exclusions**:  
   - Are `x` (background music) and `y` (decorative lights) **never** required? (No counterexamples found, but not definitively ruled out.)

---

## Policy Constraints
- **No default assumptions**: A device is only required if explicitly tied to an attribute (e.g., `d` for `remote_attendees`, `f` for `breakout_groups`).  
- **Exact matching**: The final `ready()` call must include **only** the required devices. Extra devices (e.g., `x`, `y`) cause failure even if individually enabled.  
- **Single example limitations**: Rules derived from one episode (e.g., `a` for large meetings) may not apply universally. Further testing is needed for unresolved cases.
```