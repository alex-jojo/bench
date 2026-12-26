---
name: multi-select-mr09-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The room setup requires devices **a** and **c** to be on when **presentation** and **remote_attendees** are true, and **x** and **y** to be off when **large_meeting** is false. Devices **b**, **d**, and **f** are always on, as they were initially correct and unchanged.  

**Supported Rules:**  
1. **Presentation (true)** → Device **a** must be on.  
2. **Remote_attendees (true)** and **training (true)** → Device **c** must be on.  
3. **Large_meeting (false)** → Devices **x** and **y** must be off.  
4. **Breakout_groups (true)** → No explicit rule, but **x** and **y** are off, aligning with small-group settings.  

**Unresolved Alternatives:**  
- **Device b, d, f** may be always on, but this is not proven by this trajectory alone (e.g., other bookings might require them off).  
- **Device x/y** could be required in scenarios with **large_meeting** (true), but this case rules them out.  

**Evidence:**  
- Trajectory ID: R20.  
- Initial on: **b, d, f, x, y** → **x/y** turned off due to **large_meeting** false.  
- **a** and **c** added to on due to **presentation**, **remote_attendees**, and **training**.  
- **b, d, f** remain on, consistent with initial state.  

**Policy Compliance:**  
Each device is governed by at most two attributes (e.g., **c** by **remote_attendees** and **training**). No device is required by more than two attributes.
