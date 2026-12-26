---
name: multi-select-mr08-r14
description: |
  Provisional Skill for Training Session Setup
---

### Provisional Skill for Training Session Setup

**Observed Conditions:**
- **training**: true  
- **remote_attendees**: true  
- **breakout_groups**: true  
- **presentation**: false  
- **large_meeting**: false  

**Required Devices in This Case:**
- **d (Video conferencing terminal)**: Enabled for remote attendees.  
- **f (Shared whiteboard link)**: Enabled for breakout group collaboration.  
- **e (Lectern amplification)**: Likely required for training session audio needs.  
- **b (Door occupancy sign)**: Enabled to indicate room availability.  
- **a (Main lighting)**: Enabled for visibility during the session.  

**Evidence-Based Rules:**
- **Video conferencing (d)** is required when **remote_attendees** is true.  
- **Shared whiteboard (f)** is required when **breakout_groups** is true.  
- **Lectern amplification (e)** is required for **training** sessions.  
- **Door occupancy sign (b)** and **main lighting (a)** are standard for all sessions, regardless of attributes.  

**Unresolved Alternatives:**
- **No evidence** rules out the need for **door occupancy sign (b)** or **main lighting (a)** in other scenarios.  
- **Breakout_groups** might not always require **shared whiteboard (f)** if alternate tools are used.  
- **Training** could involve other devices (e.g., projector **c**) if presentations were planned, but **presentation** was false here.  

**Citations:**
- Trajectory **R14** confirmed success with devices **a, b, d, e, f** enabled.  
- **No other historical data** is provided to generalize beyond this case.  

**Note:** This skill applies only to the observed attributes in **R14**. Other scenarios may require different devices even with similar attributes.
