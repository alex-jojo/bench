---
name: multi-select-mr02-r11
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory establishes that **devices a (Main lighting), b (Door occupancy sign), c (Projector), and e (Lectern amplification)** are required based on the attributes:  
- **presentation** (true) → requires **c (Projector)** and **e (Lectern amplification)**.  
- **large_meeting** (true) → implies **a (Main lighting)** and **b (Door occupancy sign)** for crowd management.  

**Evidence rules out**:  
- **d (Video conferencing terminal)** is unnecessary (remote_attendees is false).  
- **f (Shared whiteboard link)** and **y (Background music)** are unrequired (no mention of whiteboard or music in the request).  

**Unresolved alternatives**:  
- **b (Door occupancy sign)** may be required for large meetings, but the policy does not explicitly tie "large_meeting" to this device.  
- **a (Main lighting)** could be required for presentation visibility, but the policy allows for alternative setups.  

The final on-list included **d, f, y**, which are untested possibilities not supported by the request attributes. The task failed due to extra devices, not missing ones.  

**Rules supported**:  
- **presentation** → **c (Projector)** and **e (Lectern amplification)**.  
- **large_meeting** → **a (Main lighting)** and **b (Door occupancy sign)**.  
- **remote_attendees** (false) → **d (Video conferencing terminal)** is excluded.
