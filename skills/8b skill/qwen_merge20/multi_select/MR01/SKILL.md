

# Device Requirements Skill for Meeting Setup

## Application Procedure
1. **Evaluate Attributes**: Check the values of `training`, `remote_attendees`, `presentation`, `large_meeting`, and `breakout_groups`.
2. **Enable Devices**: Use the following rules to determine required devices. Enable one device at a time, confirming the room is ready with `ready()` only after all required devices are enabled.
3. **Validation**: Ensure the final `on` list matches the required devices exactly. Extra or missing devices cause failure.

## Conditional Rules
### **Main Lighting (a)**
- **Required** when `training = true` **or** `large_meeting = true`.  
- **Exception**: If `training = true` but `large_meeting = false` and `presentation = false`, **not required** (e.g., R09).

### **Door Occupancy Sign (b)**
- **Required** when `large_meeting = true` **or** `remote_attendees = true`.  
- **Exception**: If `training = true` but `large_meeting = false` and `remote_attendees = false`, **not required** (e.g., R16).

### **Video Conferencing Terminal (d)**
- **Required** when `remote_attendees = true`.  
- **Exception**: If `remote_attendees = false`, **not required** (e.g., R02).

### **Projector (c)**
- **Required** when `presentation = true`.  
- **Exception**: If `presentation = false`, **not required** (e.g., R16).

### **Lectern Amplification (e)**
- **Required** when `presentation = true` **or** `training = true`.  
- **Exception**: If `training = true` and `presentation = false`, **not required** (e.g., R16).

### **Shared Whiteboard Link (f)**
- **Required** when `training = true` **or** `breakout_groups = true`.  
- **Exception**: If `training = false` and `breakout_groups = false`, **not required** (e.g., R02).

### **Background Music (x) and Decorative Lights (y)**
- **Not required** unless explicitly stated in the request.  
- **Unresolved**: These devices may be optional in specific contexts (e.g., R12, R17), but no general rule applies.

## Unresolved Cases
1. **Main Lighting (a)**:  
   - Conflicting evidence in R09 suggests a may be excluded in some training scenarios. Further testing is needed to confirm if `a` is always required or conditionally required.

2. **Door Occupancy Sign (b)**:  
   - In R16, `b` was enabled but not required for a training session with `large_meeting = false` and `remote_attendees = false`. This contradicts the general rule and requires clarification.

3. **Lectern Amplification (e)**:  
   - In R09, `e` was enabled but not required for a training session without a presentation. This suggests `e` may be conditionally required based on additional factors not fully specified.

4. **Shared Whiteboard Link (f)**:  
   - In R15, `f` was excluded despite `training = true`. This implies `f` may not always be required for training sessions, but its necessity depends on untested conditions.

## Excluded Possibilities
- **Video Conferencing Terminal (d)**: Excluded when `remote_attendees = false` (e.g., R02).  
- **Projector (c)**: Excluded when `presentation = false` (e.g., R16).  
- **Lectern Amplification (e)**: Excluded when `presentation = false` and `training = true` (e.g., R16).  
- **Shared Whiteboard Link (f)**: Excluded when `training = false` and `breakout_groups = false` (e.g., R02).  

## Final Notes
- **Always Required**: `a` (Main lighting) and `b` (Door occupancy sign) when `training = true`, `large_meeting = true`, or `remote_attendees = true`.  
- **Device Priority**: Enable devices in the order of their conditional requirements (e.g., `d` for `remote_attendees`, `c` for `presentation`, `e` for `training` or `presentation`, `f` for `training` or `breakout_groups`).  
- **Validation**: Confirm the final `on` list matches the required devices exactly to avoid failure.