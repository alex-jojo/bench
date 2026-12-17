

# Device Setup Skill for Meeting Booking

## Application Procedure
1. **Initialize**: Start with all devices off.  
2. **Enable devices** in the order of priority:  
   - Always required devices first (e.g., main lighting).  
   - Conditional devices based on attributes (e.g., remote attendees, presentations).  
3. **Confirm readiness** with `ready()` after enabling all required devices.  
4. **Validate** the final on-list matches the required devices exactly.  

---

## Conditional Rules

### **Always Required**  
- **`a` (Main lighting)**: Always enabled.  
- **`b` (Door occupancy sign)**: Required if `large_meeting = true` or `remote_attendees = true`.  
- **`d` (Video conferencing terminal)**: Required if `remote_attendees = true`.  
- **`c` (Projector)**: Required if `presentation = true`.  
- **`e` (Lectern amplification)**: Required if `presentation = true` or `training = true`.  

### **Conditional on Attributes**  
- **`f` (Shared whiteboard link)**: Required if `breakout_groups = true`.  
- **`x` (Background music)**: Optional; not required unless explicitly stated.  
- **`y` (Decorative lights)**: Optional; not required unless explicitly stated.  

### **Training-Specific Rules**  
- If `training = true`:  
  - **`e` (Lectern amplification)** is required.  
  - **`d` (Video conferencing terminal)** is required if `remote_attendees = true`.  
  - **`f` (Shared whiteboard link)** is required if `breakout_groups = true`.  
  - **`b` (Door occupancy sign)** is required if `large_meeting = true` or `remote_attendees = true`.  

### **Presentation-Specific Rules**  
- If `presentation = true`:  
  - **`c` (Projector)** is required.  
  - **`e` (Lectern amplification)** is required.  
  - **`b` (Door occupancy sign)** is required if `large_meeting = true`.  

### **Large Meeting Rules**  
- If `large_meeting = true`:  
  - **`a` (Main lighting)** is required.  
  - **`b` (Door occupancy sign)** is required.  
  - **`e` (Lectern amplification)** is required for audio support.  

---

## Unresolved Cases

### **Ambiguous Requirements**  
- **`b` (Door occupancy sign)**: Required for `large_meeting = true` or `remote_attendees = true`, but its necessity in other contexts (e.g., small meetings) is unresolved.  
- **`x` (Background music)**: Not required in any tested case. May be optional depending on venue policy.  
- **`y` (Decorative lights)**: Not required in any tested case. May be optional.  

### **Conflicting Evidence**  
- **`f` (Shared whiteboard link)**: Required for `breakout_groups = true` (confirmed), but excluded in some cases (e.g., R01, R03) due to lack of breakout groups.  
- **`e` (Lectern amplification)**: Required for presentations (confirmed), but enabled in R07 without a clear necessity, suggesting it may be optional in non-presentation contexts.  

### **Untested Scenarios**  
- **`x` (Background music)** and **`y` (Decorative lights)**: No evidence confirms their necessity.  
- **`b` (Door occupancy sign)** for small meetings: Not tested in any scenario.  

---

## Exceptions and Precedence  
- **`f` (Shared whiteboard link)** is required **only** when `breakout_groups = true`.  
- **`d` (Video conferencing terminal)** is **excluded** if `remote_attendees = false`.  
- **`c` (Projector)** is **excluded** if `presentation = false`.  
- **`b` (Door occupancy sign)** is **excluded** if `large_meeting = false` and `remote_attendees = false`.  

---

## Final Notes  
- **Always prioritize attributes** (`training`, `presentation`, `large_meeting`, etc.) over device names.  
- **Avoid enabling** `x` or `y` unless explicitly stated in the request.  
- **Use the trajectory’s reward feedback** to exclude devices that were enabled but marked as unnecessary (e.g., `f` in R01).  

This skill applies to the given instance and generalizes to similar scenarios. Unresolved cases require further testing to confirm.