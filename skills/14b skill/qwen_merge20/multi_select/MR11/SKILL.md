

# Skill for Device Configuration in Booking Setup

## Application Procedure

1. **Check Attributes**: Confirm the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` from the initial request.
2. **Enable Devices**:
   - **Enable `c` (Projector)** if `presentation = true`.
   - **Enable `d` (Video conferencing terminal)** if `remote_attendees = true`.
   - **Enable `f` (Shared whiteboard link)** if `breakout_groups = true`.
   - **Enable `a` (Main lighting)** if `large_meeting = true`.
   - **Enable `b` (Door occupancy sign)** if `large_meeting = true`.
   - **Enable `e` (Lectern amplification)** if `training = true` **or** `presentation = true` (note: conflicting evidence exists; see Unresolved Cases).
3. **Confirm Readiness**: Call `ready()` only when the on-list contains **exactly** the required devices for the observed attributes. No extra or missing devices are allowed.

---

## Conditional Rules

| Device | Condition | Reward Evidence | Notes |
|--------|-----------|------------------|-------|
| `a` | `large_meeting = true` | ✅ Enabled in R01, R02, R04, R07, R12, R13, R17 | May be required for all meetings (unconfirmed). |
| `b` | `large_meeting = true` | ✅ Enabled in R01, R02, R07, R12, R13, R17 | May be required for all meetings (unconfirmed). |
| `c` | `presentation = true` | ✅ Enabled in R01, R02, R09, R13, R14, R15, R16 | Required for presentations. |
| `d` | `remote_attendees = true` | ✅ Enabled in R02, R05, R06, R08, R09, R16, R18 | Required for remote attendees. |
| `e` | `training = true` **or** `presentation = true` | ✅ Enabled in R01, R09, R13, R17 (but failed in R19) | Conflicting evidence: rewarded in some cases but excluded in others. |
| `f` | `breakout_groups = true` | ✅ Enabled in R03, R05, R06, R07, R12, R13, R16 | Required for breakout groups. |
| `x` | **Never required** | ❌ Enabled in R01, R03, R08 (0 reward) | Excluded in all tested cases. |
| `y` | **Never required** | ❌ Enabled in R01, R08, R19 (0 reward) | Excluded in all tested cases. |

---

## Unresolved Cases

1. **`e` (Lectern amplification)**:
   - **Conflict**: Enabled in R01, R09, R13, R17 (rewarded) but excluded in R19 (task failed).
   - **Uncertainty**: Is `e` required for `training = true` or `presentation = true`? Evidence is split.

2. **`a` (Main lighting)** and **`b` (Door occupancy sign)**:
   - **Ambiguity**: Enabled in R04, R08, R18 for `large_meeting = false` (no reward linkage). Could be a default policy or unrelated to attributes.

3. **`f` (Shared whiteboard link)**:
   - **Untested**: Required for `breakout_groups = true` (confirmed), but what if `training = true` or `presentation = true` without `breakout_groups`? No evidence.

4. **`x` (Background music)** and **`y` (Decorative lights)**:
   - **Unconfirmed**: Never required in tested cases, but no explicit policy rules out their use in other scenarios.

---

## Policy Notes

- **Do not assume device necessity based on names**: For example, "lighting" (`a`) is not automatically required unless `large_meeting = true`.
- **Avoid enabling untested devices**: `x` and `y` are explicitly excluded in all cases where they were enabled.
- **Fixed setup policy**: Some devices (e.g., `a` and `b`) may be required by venue policy, even when attributes do not directly indicate it.

---

## Example

**Input**:  
- `presentation = true`  
- `remote_attendees = false`  
- `training = true`  
- `large_meeting = false`  
- `breakout_groups = false`  

**Action**:  
Enable `c` (presentation), `e` (training), and `a` (unconfirmed, but enabled in R09).  
**Final on-list**: `["c", "e", "a"]` → **Fail** (if `a` is not required for non-large meetings).  
**Correct on-list**: `["c", "e"]` (exclude `a` unless `large_meeting = true`).  

---

## Final Note

This skill is based on observed patterns across 20 episodes. **Unresolved cases** (e.g., `e`, `a`, `b`) require further testing to confirm universal rules. Always verify with `ready()` after enabling devices.