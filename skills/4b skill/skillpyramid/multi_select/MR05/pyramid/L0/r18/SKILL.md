---
name: multi-select-mr05-r18
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**  
- **Presentation (true)** requires **Projector (c)** and **Lectern amplification (e)**.  
- **Training (true)** implies **Projector (c)** and **Shared whiteboard link (f)**.  
- **Remote_attendees (false)** rules out **Video conferencing terminal (d)**.  
- **Breakout_groups (false)** and **Large_meeting (false)** eliminate specialized equipment.  

**Evidence Establishes:**  
- **Projector (c)**, **Lectern amplification (e)**, and **Shared whiteboard link (f)** are required for a training session with a presentation.  
- **Main lighting (a)** is always on, as per historical defaults.  
- **Video conferencing terminal (d)** and **Door occupancy sign (b)** are unnecessary (remote_attendees = false, no breakout groups).  

**Untested Possibility:**  
- **Door occupancy sign (b)** may be required in some contexts, but the evidence does not confirm its necessity here.  

**Resolved Alternatives:**  
- **Video conferencing terminal (d)** is excluded due to remote_attendees = false.  
- **Door occupancy sign (b)** is untested but not required based on the provided attributes.  

**Provisional Skill:**  
For a training session with a presentation (training = true, presentation = true), in-person attendees (remote_attendees = false), and no breakout groups (breakout_groups = false), the required devices are **Main lighting (a)**, **Projector (c)**, **Lectern amplification (e)**, and **Shared whiteboard link (f)**. Excess devices (e.g., Video conferencing terminal (d), Door occupancy sign (b)) are unrequired and should be excluded.
