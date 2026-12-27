---
name: multi-select-mr04-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that for a booking with `large_meeting = true`, `remote_attendees = true`, `presentation = true`, and `breakout_groups = true`, the required devices are **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, **d (Video conferencing terminal)**, **e (Lectern amplification)**, and **f (Shared whiteboard link)**.  

**Supported Rules:**  
- **Video conferencing terminal (d)** is required for `remote_attendees = true`.  
- **Projector (c)** and **Lectern amplification (e)** are required for `presentation = true`.  
- **Shared whiteboard link (f)** is required for `breakout_groups = true` (collaboration in smaller groups).  
- **Main lighting (a)** is required for `large_meeting = true` (adequate illumination for a large group).  
- **Door occupancy sign (b)** is included, though its necessity is not explicitly tied to a fact, suggesting it may be part of a fixed setup policy or an untested alternative.  

**Unresolved Alternatives:**  
- **Door occupancy sign (b)** could be unnecessary for a regular meeting, but its inclusion in the final on-list (confirmed by the trajectory) implies it is required under the venue’s fixed policy.  
- **Shared whiteboard link (f)** might be optional for a presentation, but the trajectory includes it, aligning with `breakout_groups = true`.  

**Evidence Rules Out:**  
- **Background music (x)** and **Decorative lights (y)** are not required, as no evidence links them to the attributes (e.g., no mention of ambiance or entertainment).  

**Conclusion:**  
The trajectory confirms the required devices based on the given attributes, but the inclusion of `b` and `f` remains partially unverified, relying on the venue’s fixed setup policy rather than explicit fact-based rules.
