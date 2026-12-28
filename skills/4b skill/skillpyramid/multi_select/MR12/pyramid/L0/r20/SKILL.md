---
name: multi-select-mr12-r20
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory establishes that **devices a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal), and e (Lectern amplification)** are required for the booking.  

**Supported Rules**:  
- **Remote attendees (true)** necessitate **d (Video conferencing terminal)**.  
- **Large meeting (true)** requires **a (Main lighting)** and **b (Door occupancy sign)**.  
- **Lectern amplification (e)** is enabled, though the request does not explicitly mention a presentation. This may align with a fixed policy for large groups, even without a presentation.  

**Evidence Rules Out**:  
- **Projector (c)** and **Shared whiteboard link (f)** are excluded, as they are not in the on-list and the request lacks attributes (training, presentation, breakout_groups) that would justify them.  
- **Background music (x)** and **Decorative lights (y)** are not enabled, as the request does not indicate a need for ambiance or aesthetic lighting.  

**Unresolved Alternatives**:  
- **Lectern amplification (e)** may be required for the speaker’s visibility in a large group, but the absence of a presentation does not definitively rule this out.  
- **Main lighting (a)** could be a fixed policy requirement, not tied to the attributes, though the trajectory includes it.  

**Applicability**:  
The on-list **[a, b, d, e]** matches the successful outcome, confirming these devices as required. Other devices are either unnecessary or untested based on the provided evidence.
