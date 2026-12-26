---
name: multi-select-mr02-r18
description: |
  **Skill: Provisional Room Setup Policy for Large Meetings with Remote Attendees**
---

**Skill: Provisional Room Setup Policy for Large Meetings with Remote Attendees**

**Supported Rules:**
1. **Remote Attendees (true) + Large Meeting (true)** → Devices `a` and `b` should be **on**.  
   - *Evidence*: Steps 1–2 successfully turned `a` and `b` on, earning reward points. The final state included these devices, aligning with the policy's implied requirement.  
2. **Large Meeting (true)** → Device `c` should be **off** (contrary to initial state).  
   - *Evidence*: Step 3 turned `c` off, earning a reward. The final state excluded `c`, suggesting this was a correct adjustment.  

**Unresolved Alternatives:**  
- **Device `e`** may require specific handling. The initial state had `e` on, but the final state retained it. The task failed, so `e` might need to be **off** (untested possibility), or another device (e.g., `d`) might be required.  
- **Breakout Groups (false)** and **Training (false)**: No direct evidence links these to device states, leaving their impact unresolved.  

**Excluded Possibility:**  
- The policy does **not** require device `c` to remain on for large meetings. The reward for turning it off confirms this.  

**Applicability:**  
These rules apply only to bookings with `remote_attendees = true` and `large_meeting = true`. Other combinations (e.g., small meetings) are untested.  

**Trajectory Reference:**  
Episode R18 (steps 1–3, final `on` state: `["a", "b", "e"]`). Task failure suggests missing adjustments (e.g., `e` or other devices).
