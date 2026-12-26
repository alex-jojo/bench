---
name: multi-select-mr11-r05
description: |
  Provisional Skill for Instance R05
---

### Provisional Skill for Instance R05

**Supported Rules**  
1. **Video conferencing terminal (d)** is required when **remote_attendees** is true.  
   - *Evidence*: Enabled in this episode (remote_attendees = true) and contributed to task success.  

2. **Shared whiteboard link (f)** is required when **training** is true and **breakout_groups** is true.  
   - *Evidence*: Enabled in this episode (training = true, breakout_groups = true) and contributed to task success.  

3. **Main lighting (a)** and **door occupancy sign (b)** are required in this configuration.  
   - *Observation*: Both were enabled and contributed to success, but no attributes directly link them to the conditions (presentation = false, large_meeting = false).  
   - *Unresolved*: Their inclusion may depend on untested factors (e.g., default settings, venue-specific rules).  

**Untested Possibilities**  
- **Projector (c)** or **lectern amplification (e)** might be required in other scenarios (e.g., presentations, large meetings), but these were not tested here.  
- **Background music (x)** or **decorative lights (y)** are not excluded but were not enabled in this case.  

**Excluded Alternatives**  
- **No device** was ruled out as unnecessary in this case. The evidence only confirms the inclusion of d, a, b, and f.  

**Applicability**  
This skill applies to scenarios with **training = true**, **remote_attendees = true**, and **breakout_groups = true**. Other conditions (e.g., large_meeting, presentation) are not tested here.  

**Unresolved Cases**  
- The role of **main lighting (a)** and **door occupancy sign (b)** remains ambiguous without additional examples.  
- No evidence confirms whether these devices are always or never required.  

---  
**Trajectory ID**: R05  
**Observations**: Task success with devices `d`, `a`, `b`, `f` enabled.  
**Cited Attributes**: remote_attendees = true, training = true, breakout_groups = true.
