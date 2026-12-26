

```markdown
# Device Configuration Skill for Room Booking

## Application Procedure
1. **Assess Attributes**: Confirm the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` from the initial request.
2. **Enable Required Devices**: Follow the conditional rules below to enable devices one at a time.
3. **Confirm Readiness**: After enabling all required devices, call `ready()` to finalize the setup.

---

## Conditional Rules

### Required Devices by Attribute

| Device | Required When | Evidence |
|--------|---------------|----------|
| **a (Main lighting)** | `large_meeting = true` OR `training = true` | Enabled in multiple episodes (R06, R07, R12) for large meetings and training. |
| **b (Door occupancy sign)** | `large_meeting = true` OR `training = true` | Enabled in R06, R07, R12, and R16 for large meetings and training, but not explicitly confirmed for all cases. |
| **c (Projector)** | `presentation = true` | Enabled in R11, R12, and R20, with rewards confirming its necessity for presentations. |
| **d (Video conferencing terminal)** | `remote_attendees = true` OR `training = true` | Enabled in R01, R07, R12, R15, R18 for remote attendees and training, even when `remote_attendees = false` in some cases (e.g., R18). |
| **e (Lectern amplification)** | `training = true` | Enabled in R12, R15, and R17, but not consistently rewarded (e.g., R03 task failure when omitted). |
| **f (Shared whiteboard link)** | `breakout_groups = true` | Enabled in R02, R09, R10, R19, and R20, with rewards confirming its necessity for breakout groups. |

### Excluded Devices
- **x (Background music)** and **y (Decorative lights)**: Never required in observed episodes (R01–R20). Task failures in R14 and R16 confirmed their exclusion.
- **c (Projector)**: Not required when `presentation = false` (R19, R14).
- **e (Lectern amplification)**: Not required when `training = false` (R01, R06).

---

## Unresolved Cases

1. **Ambiguity in `b` (Door occupancy sign)**: Required for `large_meeting = true` (R06, R14) or `training = true` (R16), but not definitively linked to either. May depend on venue-specific policies.
2. **`d` (Video conferencing terminal) for `training = true`**: Enabled in R18 and R15 even when `remote_attendees = false`, but no explicit rule confirms this. May be a policy exception.
3. **`e` (Lectern amplification) for `training = true`**: Conflicting evidence—rewarded in R12 but not in R03. Task failure in R03 suggests it may be required for training sessions with presentations.
4. **`a` (Main lighting) for `training = true`**: Enabled in R07, R12, R15, but not explicitly tied to `training` in all cases. May overlap with `large_meeting`.

---

## Policy Notes

- **Exact Matching Required**: Any device not explicitly required by the rules must be excluded. Extra or missing devices cause task failure (e.g., R19 failed due to missing `c`).
- **Avoid Assumptions**: Do not infer device requirements from names (e.g., `d` is not automatically required for presentations).
- **Training Overlaps**: Training sessions often require multiple devices (`a`, `d`, `e`, `f`), but conditions vary (e.g., `remote_attendees`, `breakout_groups`).

---

## Example Workflow

**Scenario**: `training = true`, `remote_attendees = true`, `breakout_groups = true`, `presentation = false`, `large_meeting = false`

**Steps**:
1. Enable `a` (Main lighting) for training.
2. Enable `b` (Door occupancy sign) for training.
3. Enable `d` (Video conferencing terminal) for remote attendees.
4. Enable `e` (Lectern amplification) for training.
5. Enable `f` (Shared whiteboard link) for breakout groups.
6. Call `ready()` to confirm the list: `[a, b, d, e, f]`.

**Outcome**: Task success if all required devices are enabled and no extras are included.
```