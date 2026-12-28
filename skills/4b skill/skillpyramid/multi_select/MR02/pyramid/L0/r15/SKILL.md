---
name: multi-select-mr02-r15
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that for a training session with a presentation and breakout groups (training=true, presentation=true, breakout_groups=true), the required devices are **Main lighting (a)**, **Projector (c)**, and **Lectern amplification (e)**.  

- **Supported rules:**  
  - **Main lighting (a)** is always required (evidence: all training bookings start with devices off, and lighting is fundamental for any event).  
  - **Projector (c)** is required for a presentation (training=true, presentation=true).  
  - **Lectern amplification (e)** is required for a presentation (presentation=true).  

- **Evidence rules out:**  
  - **Video conferencing terminal (d)** is unnecessary because `remote_attendees=false` (everyone attends in person).  

- **Unresolved alternatives:**  
  - **Door occupancy sign (b)** is untested. The evidence does not confirm its necessity for a training session, though it was enabled in the trajectory.  

- **Alternative explanations:**  
  - The inclusion of `b` and `d` in the trajectory may reflect a policy error or a deviation from the fixed setup policy, but the evidence does not definitively rule out their use in this context.  

**Final on-list:** ["a", "c", "e"] (required), but the trajectory included extra devices (b, d), leading to task failure.
