

# Device Requirements for Meeting Setup

## Application Procedure
1. Initialize all devices as off.
2. Enable devices in the order of priority: **a (Main lighting)**, then **b (Door occupancy sign)**, **c (Projector)**, **d (Video conferencing terminal)**, **e (Lectern amplification)**, **f (Shared whiteboard link)**.
3. Confirm readiness with `ready()` after all required devices are enabled.

## Conditional Rules
### **Main Lighting (a)**
- **Always required** for visibility in any meeting.  
- **Exception:** Not required if `training = false`, `presentation = false`, and `breakout_groups = false` (R09).

### **Door Occupancy Sign (b)**
- **Required** when `large_meeting = true` (R01, R03, R05, R06, R10, R11, R14, R15, R17, R19, R20).  
- **Unresolved:** May be required by default for all meetings, but no explicit policy links it to `training` or `remote_attendees`.

### **Projector (c)**
- **Required** if `presentation = true` (R01, R03, R08, R11, R13, R15, R17, R18, R19).  
- **Also required** for training sessions (`training = true`) (R02, R04, R06, R14, R18).  
- **Excluded:** If `presentation = false` and `training = false` (R09).

### **Video Conferencing Terminal (d)**
- **Required** if `remote_attendees = true` (R01, R02, R04, R05, R07, R08, R10, R11, R14, R15, R17, R20).  
- **Excluded:** If `remote_attendees = false` (R03, R12, R16).

### **Lectern Amplification (e)**
- **Required** for training sessions (`training = true`) (R02, R04, R06, R08, R10, R13, R14, R18).  
- **Also required** for presentations (`presentation = true`) (R08, R13, R18).  
- **Excluded:** If `training = false` and `presentation = false` (R09).

### **Shared Whiteboard Link (f)**
- **Required** for breakout groups (`breakout_groups = true`) (R02, R05, R06, R09, R11, R14, R15, R18).  
- **Also required** for training sessions (`training = true`) (R02, R04, R06, R14, R18).  
- **Excluded:** If `breakout_groups = false` and `training = false` (R03, R12).

## Unresolved Cases
1. **Door Occupancy Sign (b):**  
   - Required for `large_meeting = true` (confirmed), but its necessity for non-large meetings (e.g., `training = true`, `remote_attendees = true`) is untested.  
   - May be a default inclusion for all meetings, but no explicit policy links it to attributes.

2. **Lectern Amplification (e):**  
   - Required for training (`training = true`) and presentations (`presentation = true`).  
   - May be redundant for presentations if audio is not needed, but evidence confirms its inclusion (R08, R13, R18).

3. **Background Music (x) and Decorative Lights (y):**  
   - Not required in any tested scenario. Their inclusion depends on unobserved factors (e.g., ambiance preferences).

## Excluded Possibilities
- **Devices not required:**  
  - `x` (Background music) and `y` (Decorative lights) are never required in any tested case.  
  - `d` (Video conferencing terminal) if `remote_attendees = false`.  
  - `c` (Projector) if `presentation = false` and `training = false`.  
  - `f` (Shared whiteboard link) if `breakout_groups = false` and `training = false`.  

## Policy Notes
- **Fixed setup policy:** Devices are required based on attributes, not names.  
- **No generalization:** Rules apply only to the specific combinations of attributes in the recorded instances.  
- **Failure conditions:** Extra devices (e.g., `d`, `y`) cause failure; missing devices (e.g., `e`, `f`) are not penalized.  

This skill applies to scenarios where `large_meeting`, `remote_attendees`, `presentation`, `training`, or `breakout_groups` are true, with precedence given to the listed conditions.