---
name: multi-select-mr01-r18
description: |
  Provisional Skill for Instance R18
---

### Provisional Skill for Instance R18

**Supported Rules**  
- **Always Required**:  
  - `a` (Main lighting) is enabled in this case, likely required for all sessions to ensure visibility.  
  - `b` (Door occupancy sign) is enabled, possibly mandatory to indicate room availability/usage.  

- **Conditionally Required**:  
  - `e` (Lectern amplification) is enabled here, which may be required for **training** sessions (as this is a training booking) or when **breakout_groups** are active (to support audio needs during group activities).  

**Applicability**  
- This configuration applies when:  
  - `training` is **true** (confirmed by the request).  
  - `breakout_groups` is **true** (explicitly stated in the request).  
  - `large_meeting` is **false** (group is small).  
  - `presentation` is **false** (no presentation planned).  
  - `remote_attendees` is **false** (all in-person).  

**Unresolved Alternatives**  
- The evidence does not rule out other possibilities, such as:  
  - Whether `e` (Lectern amplification) is required **only** for training sessions or also for breakout groups.  
  - Whether `b` (Door occupancy sign) is required for all bookings or only when remote attendees are present (though this case has none).  

**Citations**  
- Trajectory R18 successfully enabled `a`, `b`, and `e` under conditions: `training=true`, `breakout_groups=true`, `large_meeting=false`, `presentation=false`, `remote_attendees=false`.  
- The outcome confirms these devices as correct for this scenario, but does not exclude other configurations for different attribute combinations.  

**Note**  
A single example cannot establish universal rules. Future cases must validate these assumptions against new data.
