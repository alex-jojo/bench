

# Device Selection Skill for Room Setup

## Application Procedure

1. **Evaluate Attributes**: Check the booking's attributes (`large_meeting`, `remote_attendees`, `presentation`, `training`, `breakout_groups`).
2. **Enable Required Devices**:
   - **`a` (Main lighting)**: Required when `large_meeting = true`. May also be enabled by default in some cases (e.g., R15, R18), but this is unconfirmed.
   - **`b` (Door occupancy sign)**: Required when `large_meeting = true`.
   - **`c` (Projector)**: Required when `presentation = true`.
   - **`d` (Video conferencing terminal)**: Required when `remote_attendees = true`.
   - **`e` (Lectern amplification)**: Required when `training = true`.
   - **`f` (Shared whiteboard link)**: Required when `breakout_groups = true` (e.g., R13, R16), though **conflicting evidence** exists (e.g., R11, where enabling `f` caused failure). This remains **uncertain**.
3. **Avoid Unnecessary Devices**: 
   - **`x` (Background music)** and **`y` (Decorative lights)** are not required in any observed case.
   - **`c` (Projector)** is only required for `presentation = true`; not required otherwise.
   - **`e` (Lectern amplification)** is only required for `training = true`; not required otherwise.
4. **Confirm Readiness**: After enabling all required devices, call `ready()` to finalize the setup.

---

## Conditional Rules

| Attribute            | Device Required | Notes |
|---------------------|------------------|-------|
| `large_meeting = true` | `a`, `b`        | Confirmed in R01, R02, R05, R07, R13. May be default in some cases (R15, R18). |
| `presentation = true`  | `c`             | Confirmed in R02, R03, R07, R17. |
| `remote_attendees = true` | `d`         | Confirmed in R05, R06, R07, R12, R13, R16, R17, R20. |
| `training = true`      | `e`             | Confirmed in R03, R06, R08, R11, R12, R17, R19, R20. |
| `breakout_groups = true` | `f` (uncertain) | Confirmed in R13, R16, R17, R20; **conflict** in R11 (enabling `f` caused failure). |

---

## Unresolved Cases

- **`f` (Shared whiteboard link)**: Required when `breakout_groups = true` (R13, R16, R17, R20), but **conflicting evidence** exists (R11, where enabling `f` caused failure). No definitive rule can be established.
- **`a` (Main lighting)** and **`b` (Door occupancy sign)**: Enabled in cases where `large_meeting = false` (R15, R18), but this may reflect venue defaults rather than attribute-driven requirements.
- **`f`** may also be required in scenarios with `training = true` and `breakout_groups = true` (R17), but this is unconfirmed.

---

## Excluded Possibilities

- **`x` (Background music)** and **`y` (Decorative lights)** are not required in any observed case.
- **`c` (Projector)** is not required unless `presentation = true`.
- **`e` (Lectern amplification)** is not required unless `training = true`.

---

## Policy Constraints

- **No device is required solely based on its name**. Decisions must align with the attributes and evidence from historical episodes.
- **Repeated enables or invalid calls** consume turns but do not affect the final on-list.
- **Task success** depends on the final on-list containing **exactly** the required devices. Extra or missing devices cause failure.

---

## Example Configuration

### Scenario: Large meeting with remote attendees, presentation, and breakout groups (no training)

**Enabled Devices**:  
- `a` (Main lighting)  
- `b` (Door occupancy sign)  
- `c` (Projector)  
- `d` (Video conferencing terminal)  
- `f` (Shared whiteboard link)  

**Reasoning**:  
- `large_meeting = true` → `a`, `b`  
- `remote_attendees = true` → `d`  
- `presentation = true` → `c`  
- `breakout_groups = true` → `f`  
- `training = false` → `e` not required  

**Final Step**: `ready()` to confirm.