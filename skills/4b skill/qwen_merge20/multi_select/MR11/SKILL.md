

```markdown
# Skill: Select Required Devices for Booking

## Application Procedure
1. **Evaluate Attributes**: Check the values of `training`, `large_meeting`, `remote_attendees`, `breakout_groups`, and `presentation`.
2. **Enable Devices**: Activate devices based on the following rules. Each device must be enabled exactly once.
3. **Confirm Readiness**: Call `ready()` only after the on-list contains exactly the required devices. Missing or extra devices cause failure.

---

## Conditional Rules

### **Always Required**
- **Main lighting (a)**: Always enabled due to venue policy, regardless of attributes.  
- **Door occupancy sign (b)**: Enabled per venue policy, even if not explicitly tied to attributes.

### **Required Based on Attributes**
- **Projector (c)**: Required if `training` or `presentation` is true.  
- **Video conferencing terminal (d)**: Required if `remote_attendees` is true.  
- **Shared whiteboard link (f)**: Required if `breakout_groups` is true.  
- **Lectern amplification (e)**: Required if `presentation` is true.  
- **Main lighting (a)**: Required if `large_meeting` is true.  

### **Excluded**
- **Video conferencing terminal (d)**: Excluded if `remote_attendees` is false.  
- **Background music (x)**: Excluded unless explicitly required by the request.  
- **Decorative lights (y)**: Excluded unless explicitly required by the request.  
- **Shared whiteboard link (f)**: Excluded if `breakout_groups` is false and `training` is false.  

### **Policy-Driven Defaults**
- **Main lighting (a)** and **door occupancy sign (b)** are always enabled per venue policy, even if not explicitly tied to attributes.  

---

## Unresolved Cases
1. **Door occupancy sign (b)**: Enabled in some trajectories but not explicitly required by attributes. Its inclusion may be due to venue policy, not attribute logic.  
2. **Shared whiteboard link (f)**: Required for `breakout_groups` (true), but its necessity for non-training contexts remains untested.  
3. **Lectern amplification (e)**: Enabled for `presentation` (true), but its necessity for non-presentation contexts is unresolved.  
4. **Background music (x)**: Not required unless explicitly stated in the request. Its inclusion in trajectories may be an error.  

---

## Final On-List Requirements
- **Exact Match**: The on-list must contain **only** the devices required by the attributes and policy.  
- **Failure Conditions**:  
  - Missing required devices (e.g., `c` for `training` or `d` for `remote_attendees`).  
  - Extra devices (e.g., `x`, `y`, or `b` if not tied to attributes).  

---

## Example Scenarios
- **Training + Large Meeting + Remote Attendees**: Enable `a`, `c`, `d`, `f`, `e`.  
- **Training + Presentation + No Breakout Groups**: Enable `a`, `c`, `e`.  
- **Large Meeting + No Training**: Enable `a`, `b` (per policy).  

**Note**: Always validate the on-list against the final `ready()` call to ensure completeness and correctness.
```