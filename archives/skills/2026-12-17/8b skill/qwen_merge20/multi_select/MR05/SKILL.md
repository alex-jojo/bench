

```markdown
# Device Enablement Skill for Meeting Booking

## Application Procedure
1. **Initialize**: Start with all devices off.  
2. **Enable Devices**: Use `enable_device(device)` for each required device in the order of priority (see Conditional Rules).  
3. **Confirm Readiness**: Call `ready()` once all required devices are enabled.  
4. **Verify**: Ensure the final on-list matches the required devices. Missing or extra devices cause failure.  

---

## Conditional Rules

### **Always Required Devices**  
- **Main lighting (a)**: Enabled for all meetings.  
- **Door occupancy sign (b)**: Enabled for large meetings (`large_meeting = true`) or when the room is actively booked.  

### **Attribute-Driven Devices**  
- **Projector (c)**: Required if `presentation = true`.  
- **Video conferencing terminal (d)**: Required if `remote_attendees = true`.  
- **Lectern amplification (e)**: Required if `training = true`.  
- **Shared whiteboard link (f)**: Required if `breakout_groups = true`.  

### **Exclusions**  
- **Projector (c)**: Not required if `presentation = false`.  
- **Video conferencing terminal (d)**: Not required if `remote_attendees = false`.  
- **Lectern amplification (e)**: Not required if `training = false`.  
- **Shared whiteboard link (f)**: Not required if `breakout_groups = false`.  

### **Special Cases**  
- **Training + Large Meeting**:  
  - **Lectern amplification (e)** and **door occupancy sign (b)** are required.  
- **Remote Attendees + Presentation**:  
  - **Video conferencing terminal (d)** and **projector (c)** are required.  
- **Breakout Groups + Training**:  
  - **Shared whiteboard link (f)** and **lectern amplification (e)** are required.  

---

## Unresolved Cases  

1. **Door Occupancy Sign (b)**:  
   - Enabled in large meetings but not explicitly tied to `large_meeting` in all cases. May depend on venue policy.  

2. **Shared Whiteboard Link (f)**:  
   - Required for breakout groups in some scenarios but not confirmed in all. Evidence suggests it may be optional in certain configurations.  

3. **Background Music (x)** and **Decorative Lights (y)**:  
   - Not required in any confirmed case. Their inclusion is untested and likely optional.  

4. **Projector (c)** in Breakout Groups:  
   - Unresolved whether it is required for breakout groups when `presentation = false`.  

---

## Policy Notes  
- **Device Dependencies**: Each device is governed by at most two attributes.  
- **Conflict Resolution**: If two rules appear to conflict, check if they apply under different conditions. For example, `large_meeting` and `training` may both require `e` (lectern amplification).  
- **Unconfirmed Exceptions**: If a device is enabled but not rewarded (e.g., `x` in R18), it is considered unnecessary for the observed case.  

```