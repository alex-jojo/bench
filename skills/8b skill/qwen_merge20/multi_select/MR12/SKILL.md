

```markdown
# Device Requirements for Room Booking

## Application Procedure
1. **Evaluate attributes**: Check `training`, `remote_attendees`, `presentation`, `large_meeting`, and `breakout_groups`.
2. **Enable devices** based on the following rules, prioritizing conditions that match the observed attributes.
3. **Call `ready()`** once all required devices are enabled. Confirm success if the final on-list matches the required devices.

---

## Conditional Rules

### **Required Devices and Conditions**
- **Video Conferencing Terminal (d)**:  
  - Required if `remote_attendees = true`.  
  - Confirmed by trajectories where enabling `d` earned a reward (R01, R03, R05, R12, R16, R18, R19, R20).

- **Projector (c)**:  
  - Required if `presentation = true`.  
  - Confirmed by trajectories where enabling `c` earned a reward (R03, R05, R07, R09, R11, R14, R19).  
  - Excluded if `presentation = false` (R01, R04, R06, R08, R10, R15).

- **Shared Whiteboard Link (f)**:  
  - Required if `breakout_groups = true`.  
  - Confirmed by trajectories where enabling `f` earned a reward (R01, R02, R07, R08, R10, R15, R16).  
  - Excluded if `breakout_groups = false` (R03, R04, R06, R11, R13, R17).

- **Main Lighting (a)**:  
  - Required for **training** sessions (R01, R02, R05, R07, R09, R13, R15, R16).  
  - Required for **large_meeting** (R04, R06, R08, R14, R19, R20).  
  - Always required (R02, R05, R07, R13, R16).  
  - **Unresolved**: Conflicts exist between "always required" (R02, R05) and "required for training/large_meeting" (R01, R04). Policy allows exceptions, so **main lighting is required if any of the following is true**: `training = true`, `large_meeting = true`, or as a default.

- **Door Occupancy Sign (b)**:  
  - Required for **large_meeting** (R04, R06, R08, R14, R19, R20).  
  - Required for **training** (R01, R02, R05, R07, R09, R13, R15, R16).  
  - **Unresolved**: Conflicts exist between "required for large_meeting" (R04) and "required for training" (R02). Policy allows exceptions, so **door occupancy sign is required if any of the following is true**: `large_meeting = true`, `training = true`, or as a default.

- **Lectern Amplification (e)**:  
  - Required if `training = true` and `large_meeting = true` (R04, R17).  
  - Required if `presentation = true` (R06, R17).  
  - **Unresolved**: Conflicts exist between "required for training + large_meeting" (R04) and "required for presentation" (R06). Policy allows exceptions, so **lectern amplification is required if any of the following is true**: `training = true` and `large_meeting = true`, or `presentation = true`.

- **Background Music (x)** and **Decorative Lights (y)**:  
  - Not required in any observed case. Excluded by reward feedback (R02, R05, R08, R10, R15, R18).  
  - **Unresolved**: May be optional in untested scenarios.

---

## Unresolved Cases

### 1. **Main Lighting (a)**
- **Conflict**: Some sources claim it is "always required" (R02, R05), while others tie it to `training` or `large_meeting` (R01, R04).  
- **Policy**: The underlying policy may differ from expectations. **Main lighting is required if any of the following is true**: `training = true`, `large_meeting = true`, or as a default.

### 2. **Door Occupancy Sign (b)**
- **Conflict**: Some sources claim it is required for `training` (R02, R05), while others tie it to `large_meeting` (R04).  
- **Policy**: **Door occupancy sign is required if any of the following is true**: `training = true`, `large_meeting = true`, or as a default.

### 3. **Lectern Amplification (e)**
- **Conflict**: Some sources claim it is required for `training + large_meeting` (R04), while others tie it to `presentation` (R06).  
- **Policy**: **Lectern amplification is required if any of the following is true**: `training = true` and `large_meeting = true`, or `presentation = true`.

### 4. **Shared Whiteboard Link (f)**
- **Conflict**: Some sources suggest it is required for `breakout_groups` (R01, R02, R07, R08, R10, R15, R16), but no evidence confirms its necessity in all cases.  
- **Policy**: **Shared whiteboard link is required if `breakout_groups = true`**, but may be optional in untested scenarios (e.g., if breakout groups use alternative tools).

### 5. **Video Conferencing Terminal (d)**
- **Conflict**: Some sources suggest it is required for `remote_attendees` (R01, R03, R05, R09, R11, R12, R16, R18, R19, R20), but no evidence confirms its necessity in all cases.  
- **Policy**: **Video conferencing terminal is required if `remote_attendees = true`**, but may be optional in untested scenarios (e.g., if remote attendees use alternative tools).

---

## Excluded Devices

- **Projector (c)**: Not required if `presentation = false` (R01, R04, R06, R08, R10, R15).  
- **Background Music (x)**: Not required in any observed case (R02, R05, R08, R10, R15, R18).  
- **Decorative Lights (y)**: Not required in any observed case (R02, R05, R08, R10, R15, R18).  

---

## Notes
- **Policy**: Devices are required based on up to two attributes (e.g., `f` aligns with `training` and `breakout_groups`).  
- **Historical Records**: Training bookings start with all devices off. A successful final on-list confirms the correct devices.  
- **Unresolved**: Some device requirements (e.g., `a`, `b`, `e`) may depend on untested policies or context-specific factors.  
- **Error Handling**: If a device is enabled but not rewarded, it is considered unnecessary.  
- **Final Check**: Confirm the on-list matches the required devices before calling `ready()`. Missing or extra devices cause failure.  
```