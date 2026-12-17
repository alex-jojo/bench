

# Skill: Device Requirements for Room Booking Based on Attributes

## Application Procedure
1. **Initialize**: Start with all devices off.
2. **Evaluate Attributes**: Check the values of `training`, `breakout_groups`, `presentation`, `remote_attendees`, and `large_meeting`.
3. **Enable Devices**: Activate devices based on the following rules, one at a time.
4. **Confirm Readiness**: Call `ready()` once all required devices are enabled. The final on-list must match the required devices exactly.

---

## Conditional Rules

### **Main Lighting (a)**  
- **Always Required**: Enable `a` unconditionally.  
- **Evidence**: All trajectories include `a` as a baseline necessity.  

---

### **Door Occupancy Sign (b)**  
- **Required When**:  
  - `large_meeting = true` **OR**  
  - `remote_attendees = true`  
- **Evidence**: Enabled in all cases with `large_meeting = true` or `remote_attendees = true` (e.g., R01, R02, R05).  
- **Unresolved**: No explicit policy links `b` to other attributes (e.g., training), but its inclusion aligns with successful trajectories.  

---

### **Projector (c)**  
- **Required When**: `presentation = true`  
- **Excluded When**: `presentation = false`  
- **Evidence**: Enabled in R02, R06, R15 (rewarded) and excluded in R03, R04 (no reward).  
- **Conflict Resolution**: `c` is not required for training sessions without a presentation (e.g., R04).  

---

### **Video Conferencing Terminal (d)**  
- **Required When**: `remote_attendees = true`  
- **Excluded When**: `remote_attendees = false`  
- **Evidence**: Enabled in R02, R05, R15 (rewarded) and excluded in R04 (task failure).  
- **Unresolved**: May be unnecessary for in-person-only presentations (e.g., R01).  

---

### **Lectern Amplification (e)**  
- **Required When**:  
  - `training = true` **AND**  
  - `presentation = true`  
- **Excluded When**: `training = false` **OR** `presentation = false`  
- **Evidence**: Enabled in R05, R16 (rewarded) and excluded in R03, R10 (no reward).  
- **Conflict Resolution**: `e` is not required for training sessions without a presentation (e.g., R04).  

---

### **Shared Whiteboard Link (f)**  
- **Required When**: `breakout_groups = true`  
- **Excluded When**: `breakout_groups = false`  
- **Evidence**: Enabled in R01, R05, R15 (rewarded) and excluded in R02, R06 (no reward).  
- **Unresolved**: May be unnecessary for training sessions without breakout groups (e.g., R02).  

---

### **Background Music (x)**  
- **Unresolved**: No attribute or evidence confirms its necessity.  
- **Evidence**: Enabled in R08, R17 (no reward) and excluded in R05, R15 (no mention).  

---

### **Decorative Lights (y)**  
- **Unresolved**: No attribute or evidence confirms its necessity.  
- **Evidence**: Enabled in R07, R12 (no reward) and excluded in R05, R15 (no mention).  

---

## Unresolved Cases

1. **Door Occupancy Sign (b)**:  
   - **Possibility**: Required for `large_meeting = true` (confirmed) but untested for other scenarios (e.g., training sessions without large groups).  

2. **Lectern Amplification (e)**:  
   - **Possibility**: May be required for training sessions regardless of presentation (e.g., R04’s failed trajectory).  

3. **Shared Whiteboard Link (f)**:  
   - **Possibility**: May be required for training sessions without breakout groups (e.g., R02’s failed trajectory).  

4. **Background Music (x) and Decorative Lights (y)**:  
   - **Possibility**: Optional for ambiance, but no policy confirms their necessity.  

---

## Final Notes

- **Avoid Conflicts**: Use the `large_meeting`, `remote_attendees`, and `presentation` attributes to prioritize devices.  
- **Test Exclusions**: If a device is enabled but not rewarded (e.g., `x`, `y`), it is unnecessary.  
- **Confirm Readiness**: Only call `ready()` after enabling all required devices. Extra or missing devices cause failure.  

This skill synthesizes all observed rules, resolving conflicts through evidence and preserving unresolved cases for further testing.