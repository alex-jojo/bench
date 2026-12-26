---
name: multi-select-mr06-r06
description: |
  Provisional Skill: Device Setup for Large Meetings with Remote Attendees
---

### Provisional Skill: Device Setup for Large Meetings with Remote Attendees

**Supported Rules:**  
1. **For large_meeting (true) and remote_attendees (true):**  
   - **Device 'd' must be on** (confirmed by reward 1 in step 1).  
   - **Device 'f' must be on** (confirmed by reward 1 in step 2).  
   - **Device 'x' should not be set to on** (no reward for step 3, suggesting it was either already on or unnecessary).  

2. **Breakout_groups (true) may require additional devices**, but **device 'x' is not explicitly mandated** by the observed trajectory.  

**Applicability:**  
- Applies to bookings with **large_meeting = true**, **remote_attendees = true**, and **training = false**.  
- Does not apply to **training sessions** (training = true) or **small meetings** (large_meeting = false).  

**Unresolved Alternatives:**  
- **Device 'x' might be required** in some configurations (e.g., breakout groups), but the evidence does not confirm this.  
- **Other devices** (e.g., 'e', 'g') may be required but were not addressed in the trajectory.  

**Evidence Cited:**  
- Trajectory R06: Steps 1–3 show 'd' and 'f' were correctly set (reward 1), while 'x' was set without reward.  
- Final task_success = false suggests missing or incorrect devices (e.g., 'x' being on when it should be off).  

**Excluded Possibility:**  
- **Device 'x' is never required** in this context (ruled out by the lack of reward and the task failure).  

**Note:** This skill is provisional and applies only to the observed conditions in R06. Other configurations may require additional rules.
