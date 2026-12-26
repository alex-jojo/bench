---
name: multi-select-mr03-r20
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Device Configuration Rules Based on Booking Attributes**  
The trajectory establishes that devices are activated based on the intersection of **presentation**, **remote_attendees**, **training**, **large_meeting**, and **breakout_groups**.  

#### **Supported Rules**  
1. **Presentation (true)** → **Device "a" is on** (tested in this episode).  
2. **Remote_attendees (true)** → **Device "a" is on** (tested in this episode).  
3. **Training (true)** → **Device "c" is on** (tested in this episode).  
4. **Breakout_groups (true)** → **Device "c" is on** (tested in this episode).  
5. **Large_meeting (false)** → **Devices "x" and "y" are off** (tested in this episode).  

#### **Unresolved Alternatives**  
- **Devices "b", "d", "f"** are on in the final state, but their activation depends on **untested attributes** (e.g., "large_meeting" is false, but these devices may still be required for other unspecified reasons).  
- **Devices "x" and "y"** are off in this episode, but their necessity could depend on **unobserved scenarios** (e.g., breakout groups requiring additional screens or projectors).  

#### **Evidence-Based Exclusions**  
- **Devices "x" and "y" are not required** in this booking due to **breakout_groups (true)** and **large_meeting (false)**, as they were explicitly turned off.  
- **Device "c" is required** for **training (true)** and **breakout_groups (true)**, confirmed by the trajectory.  

#### **Untested Possibilities**  
- Whether **devices "b", "d", "f"** are required in scenarios where **large_meeting is true** (not observed here).  
- Whether **devices "x" or "y"** are needed for **remote_attendees (true)** in other configurations.  

This skill reflects the observed rules but preserves ambiguity for untested cases.
