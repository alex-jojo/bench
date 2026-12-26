

# Synthesized Skill for Device Setup in Booking Tasks

## Application Procedure
1. **Evaluate Attributes**: Determine the truth values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` from the request.
2. **Enable Devices**: Use the conditional rules below to enable required devices one at a time. Each device must be enabled exactly once.
3. **Confirm Readiness**: Call `ready()` once all required devices are enabled and no extraneous devices are included.

---

## Conditional Rules

### Always Required
- **a (Main lighting)**: Required when `large_meeting = true` (observed in R01, R04, R08, R11, R12, R13, R18, R20).
- **d (Video conferencing terminal)**: Required when `remote_attendees = true` (R02, R05, R06, R07, R09, R11, R15, R17, R19, R20).
- **c (Projector)**: Required when `presentation = true` (R01, R05, R06, R07, R15, R20).
- **e (Lectern amplification)**: Required when `presentation = true` (R01, R06, R16, R20).
- **f (Shared whiteboard link)**: Required when `breakout_groups = true` (R02, R03, R04, R05, R08, R09, R12, R13, R14, R16, R18, R20).

### Contextual Requirements
- **b (Door occupancy sign)**: Required when `large_meeting = true` (R01, R04, R08, R11, R12, R13, R18, R20). *Uncertain if required for small groups (see Unresolved Cases).*
- **x/y (Background music/Decorative lights)**: Excluded in all observed cases (no evidence of necessity).

### Exclusions
- **d (Video conferencing terminal)**: Not required when `remote_attendees = false` (R07, R13, R14, R16, R18, R19).
- **f (Shared whiteboard link)**: Not required when `breakout_groups = false` (R07, R11, R15, R17).
- **c (Projector)**: Not required when `presentation = false` (R02, R03, R08, R13, R14, R17, R18).
- **e (Lectern amplification)**: Not required when `presentation = false` (R02, R03, R08, R13, R14, R17, R18).
- **b (Door occupancy sign)**: Not required when `large_meeting = false` (R07, R11, R15, R17, R19).

---

## Unresolved Cases
1. **Main Lighting (a)**:  
   - Required for `large_meeting = true`, but unclear if it is universally required or only in conjunction with other attributes (e.g., `presentation` or `training`).  
   - No evidence rules out its necessity in small meetings or non-presentation events.

2. **Video Conferencing Terminal (d)**:  
   - Enabled in R03, R04, R16, R19 despite `remote_attendees = false`. This may indicate a policy that requires `d` for `training` or `breakout_groups`, but no definitive evidence exists.

3. **Shared Whiteboard Link (f)**:  
   - Enabled in R16, R19, and R20 when `breakout_groups = false` (due to `training = true`). This suggests it might be required for `training` regardless of `breakout_groups`, but this is untested.

4. **Door Occupancy Sign (b)**:  
   - Enabled in R17 and R19 when `large_meeting = false`, but task failure occurred. This implies it may not be required for small groups, but the policy is unclear.

---

## Policy Notes
- **Attribute-Device Mapping**: Devices are evaluated per attribute, not by name (e.g., `d` is tied to `remote_attendees`, not "video conferencing").
- **Fixed Setup Policy**: Some devices (e.g., `a`) may be required by default, but this is not explicitly stated in the policy.
- **Exclusions via Failure**: A failed submission (e.g., R07, R08) provides evidence against a device being required in that specific context.

---

## Example Application
**Request**: Training session with `presentation = true`, `remote_attendees = false`, `breakout_groups = true`, `large_meeting = true`.  
**Enabled Devices**:  
- `a` (Main lighting) – `large_meeting = true`  
- `b` (Door occupancy sign) – `large_meeting = true`  
- `c` (Projector) – `presentation = true`  
- `e` (Lectern amplification) – `presentation = true`  
- `f` (Shared whiteboard link) – `breakout_groups = true`  
**Final Call**: `ready()` after enabling all five devices.