---
name: multi-select-mr03-r02
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `remote_attendees` is true, `training` is true, `breakout_groups` is true, and `presentation` is false, the required devices are:  
- **a (Main lighting)** – Always required for any session.  
- **b (Door occupancy sign)** – Required to indicate remote attendance.  
- **d (Video conferencing terminal)** – Required for remote attendees.  
- **f (Shared whiteboard link)** – Required for breakout group collaboration.  

**Observations:**  
- In trajectory R02, enabling **a**, **b**, **d**, and **f** was rewarded (cumulative points 4), but the episode failed due to an extra device **c (Projector)** being enabled (reward 0). This rules out **c** as required when `presentation` is false.  
- The inclusion of **b** (Door occupancy sign) was rewarded, suggesting it is tied to `remote_attendees`.  

**Unresolved Alternatives:**  
- **b (Door occupancy sign)** might also be required for `large_meeting` or other attributes, but this case only confirms its use with `remote_attendees`.  
- **x (Background music)** and **y (Decorative lights)** were not tested in this episode and remain unclassified.  

**Excluded Possibilities:**  
- **c (Projector)** is not required when `presentation` is false, even during training.  
- **e (Lectern amplification)** and **x/y** are not triggered by the given attributes.  

**Citations:**  
- Trajectory R02: Enabled **a**, **b**, **d**, **f** (rewarded), but **c** caused failure.  
- Policy: Devices are evaluated per attribute, not by name alone.
