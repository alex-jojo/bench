

# Device Requirements for Meeting Setup

## Application Procedure
1. **Initialize**: Start with all devices off.
2. **Evaluate Attributes**: Check the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
3. **Enable Devices**: Follow the conditional rules below to enable required devices one at a time.
4. **Confirm Readiness**: Call `ready()` once all required devices are enabled. Success requires an exact match of required devices.

---

## Conditional Rules

### **Projector (c)**
- **Required** when:
  - `presentation = true` (confirmed in R01, R03, R05, R15, R20)
- **Excluded** when:
  - `presentation = false` (R02, R07, R19)

### **Lectern Amplification (e)**
- **Required** when:
  - `presentation = true` (R01, R05, R15, R20)
  - `training = true` (R04, R16)
- **Excluded** when:
  - `presentation = false` and `training = false` (R07, R19)

### **Main Lighting (a)**
- **Required** when:
  - `large_meeting = true` (R01, R04, R05, R11, R10)
  - `training = true` (R03, R07, R17)
- **Excluded** when:
  - `large_meeting = false` and `training = false` (R02, R12)

### **Video Conferencing Terminal (d)**
- **Required** when:
  - `remote_attendees = true` (R02, R05, R15, R17, R19)
- **Excluded** when:
  - `remote_attendees = false` (R01, R07, R12)

### **Shared Whiteboard Link (f)**
- **Required** when:
  - `breakout_groups = true` (R03, R04, R05, R13, R17)
- **Excluded** when:
  - `breakout_groups = false` (R01, R02, R12)

### **Door Occupancy Sign (b)**
- **Required** when:
  - `large_meeting = true` (R01, R04, R05, R11, R10)
- **Excluded** when:
  - `large_meeting = false` (R02, R12)

### **Background Music (x)**
- **Never Required** (excluded in all trajectories; no evidence supports inclusion).

### **Decorative Lights (y)**
- **Never Required** (excluded in all trajectories; no evidence supports inclusion).

---

## Unresolved Cases

### **Door Occupancy Sign (b)**
- **Conflict**: Required for `large_meeting` (R01, R04) but not explicitly tied to `training` (R07, R17). Policy ambiguity remains.

### **Main Lighting (a)**
- **Conflict**: Required for `training` (R07, R17) but not explicitly tied to `training` in all cases (R02, R12). Could be a default requirement.

### **Video Conferencing Terminal (d)**
- **Conflict**: Enabled in R04 despite `remote_attendees = false`, suggesting possible policy exceptions for `training` (R16).

### **Shared Whiteboard Link (f)**
- **Conflict**: Required for `breakout_groups` (R03, R05), but R19 excludes it despite `training = true`. Could depend on additional context.

### **Lectern Amplification (e)**
- **Conflict**: Required for `presentation` (R01, R15) but not explicitly tied to `training` (R16). Could be optional for `training` in some cases.

---

## Excluded Possibilities

- **Projector (c)**: Not required for `training` without `presentation` (R07, R19).
- **Background Music (x)** and **Decorative Lights (y)**: Never included in successful trajectories.
- **Video Conferencing Terminal (d)**: Not required for in-person-only sessions (R01, R07).

---

## Policy Notes

- **Device Precedence**: A device required by one attribute takes priority over others (e.g., `presentation` > `training` for `c`).
- **Fixed Setup**: Some devices (e.g., `a`, `b`) may be required by default for `large_meeting` or `training` regardless of other attributes.
- **Attribute Limits**: A device is required by **at most two** attributes (e.g., `a` for `large_meeting` and `training`).

---

## Final Validation

- **Success**: `ready()` succeeds only if the on-list matches the exact required devices.
- **Failure**: Extra or missing devices (e.g., `d` in R07, `b` in R19) cause failure.