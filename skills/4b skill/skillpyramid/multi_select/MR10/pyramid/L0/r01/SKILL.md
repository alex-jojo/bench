---
name: multi-select-mr10-r01
description: |
  Supported Rules
---

**Skill Output**  
The trajectory confirms that devices **a (Main lighting)**, **b (Door occupancy sign)**, and **d (Video conferencing terminal)** are required for the booking.  

### Supported Rules  
1. **Large meeting (true)**: Requires **a (Main lighting)** for adequate illumination in a large space.  
2. **Remote attendees (true)**: Requires **d (Video conferencing terminal)** to accommodate remote participants.  
3. **Door occupancy sign (b)**: Likely required for large events to manage entry/exit, though not explicitly tied to a fact.  

### Excluded Devices  
- **c (Projector)**, **e (Lectern amplification)**, **f (Shared whiteboard link)**, **x (Background music)**, **y (Decorative lights)**: Not required because:  
  - No **presentation** (fact: `presentation = false`).  
  - No **training** (fact: `training = false`).  
  - No **breakout groups** (fact: `breakout_groups = false`).  

### Unresolved Alternatives  
- **b (Door occupancy sign)**: While enabled in the trajectory, its necessity is not explicitly tied to any fact. It could be an untested possibility (e.g., required for large events) or a redundant device.  
- **d (Video conferencing terminal)**: Required for remote attendees, but no other fact directly links it to the scenario.  

### Conclusion  
The evidence supports **a, b, d** as required. Other devices are ruled out based on fact negations. The trajectory’s success confirms the correct on-list.
