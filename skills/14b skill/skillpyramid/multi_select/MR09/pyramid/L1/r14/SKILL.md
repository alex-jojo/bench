---
name: multi-select-mr09-r14
description: |
  Provisional Skill for Instance R14 with reused video conferencing logic
---

### Provisional Skill for Instance R14

**Supported Rules (Established by Observations):**  
- **Projector (c)** is required when `presentation` is true (observed in R14).  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true (observed in R14).  
- **Door occupancy sign (b)** is required when `large_meeting` is true (observed in R14).  
- **Main lighting (a)** was enabled in this case, but its necessity is unresolved (could be context-dependent or coincidental).  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (delegated to shared skill).

**Excluded Possibilities (Ruled Out by Evidence):**  
- **Lectern amplification (e)**, **background music (x)**, and **decorative lights (y)** are not required in this scenario (not enabled in R14).  

**Unresolved Alternatives:**  
- The role of **main lighting (a)** remains ambiguous. Its inclusion in R14 may be due to `large_meeting` or another untested condition.  
- No evidence confirms whether `large_meeting` universally requires `b` and `a`, or if these are context-specific.  

**Applicability:**  
This skill applies to bookings with `remote_attendees`, `presentation`, `breakout_groups`, and `large_meeting` attributes. It does not address cases where `training` is true or other combinations of attributes.  

**Citations:**  
- Trajectory R14: Devices `a`, `b`, `c`, `d`, `f` were enabled and confirmed as correct.  
- Policy: Attributes (e.g., `remote_attendees`, `presentation`) directly correlate with specific devices in this case.

## Workflow
1. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: device d enabled]
2. If `presentation` is true, enable device `c` (Projector) using `enable_device("c")`
3. If `breakout_groups` is true, enable device `f` (Shared whiteboard link) using `enable_device("f")`
4. If `large_meeting` is true, enable device `b` (Door occupancy sign) using `enable_device("b")`
5. If `main lighting (a)` is required (context unresolved), enable device `a` using `enable_device("a")`

## Verification
- Confirm device `d` is enabled via reuse reference when `remote_attendees` is true
- Verify devices `c`, `f`, `b`, and `a` (if applicable) are enabled according to their respective conditions
