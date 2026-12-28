---
name: multi-select-mr09-r16
description: |
  Supported Rules
---

**Skill Output**  
The trajectory confirms that devices **a (Main lighting)**, **b (Door occupancy sign)**, **d (Video conferencing terminal)**, and **f (Shared whiteboard link)** are required for the booking.  

### Supported Rules  
1. **Training (true)**: The video conferencing terminal (**d**) is enabled to support remote attendees.  
2. **Remote attendees (true)**: The video conferencing terminal (**d**) is required for remote participation.  
3. **Breakout groups (true)**: The shared whiteboard link (**f**) is enabled to facilitate collaboration in smaller groups.  
4. **Small group (false)**: The door occupancy sign (**b**) and main lighting (**a**) are enabled as general requirements for any event.  

### Excluded Possibilities  
- **Projector (c)**: Not enabled, as the request explicitly states no presentation is planned.  
- **Background music (x)** and **Decorative lights (y)**: Not required, as the request contains no mention of ambiance or entertainment.  

### Unresolved Alternatives  
- **Lectern amplification (e)**: Not tested; its necessity depends on whether the training session requires audio amplification, but the trajectory does not include it.  
- **Door occupancy sign (b)**: While enabled, its role in this context is not explicitly tied to the attributes (e.g., it could be a general requirement).  

### Key Evidence  
- **Trajectory ID R16**: Enabled devices **a, b, d, f** after confirming the room is ready.  
- **Outcome**: Task success confirms the on-list contains exactly the required devices.  

This skill applies when a training session has remote attendees, breakout groups, and no presentation, with a small group size.
