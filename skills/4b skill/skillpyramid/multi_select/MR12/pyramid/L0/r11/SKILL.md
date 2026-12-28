---
name: multi-select-mr12-r11
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that for a training session with remote attendees, a presentation, and a large group, the required devices are **a (Main lighting)**, **c (Projector)**, **d (Video conferencing terminal)**, **e (Lectern amplification)**, and **f (Shared whiteboard link)**.  

- **Evidence for inclusion:**  
  - `remote_attendees = true` → **d (Video conferencing terminal)** is required.  
  - `training = true` and `presentation = true` → **c (Projector)** and **f (Shared whiteboard link)** are required.  
  - `presentation = true` → **e (Lectern amplification)** is required.  
  - `large_meeting = true` → **a (Main lighting)** is always required (historical policy).  

- **Evidence for exclusion:**  
  - **b (Door occupancy sign)** and **x (Background music)** are unnecessary in this context.  
  - **y (Decorative lights)** is not required for a training session with a presentation.  

- **Unresolved alternative:**  
  The trajectory failed because **f (Shared whiteboard link)** was not enabled. While the policy does not explicitly tie `training` to a whiteboard, the failure suggests **f is required** in this scenario. This remains an untested possibility, as the evidence only confirms its necessity through the task’s failure.  

**Provisional Rule:**  
For training sessions with remote attendees, a presentation, and a large group, **f (Shared whiteboard link)** is required.
