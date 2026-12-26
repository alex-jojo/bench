---
name: multi-select-mr08-r08
description: |
  **Provisional Skill: Room Setup Policy for Training & Large Meetings**
---

**Provisional Skill: Room Setup Policy for Training & Large Meetings**  
The observations establish that when **training** is true, **large_meeting** is true, and **remote_attendees** is true, the following devices must be on:  
- **a** (projector/microphone) and **b** (audio equipment) are required for training sessions.  
- **d** and **e** (remote access devices) are required for remote attendees.  
- **f** (unrelated device) is explicitly turned off, ruling out its necessity in this configuration.  

**Rules Supported by Evidence**:  
1. **Training (true)** → Devices **a** and **b** must be on.  
2. **Large meeting (true)** → Devices **d** and **e** are required for remote attendees.  
3. **Remote attendees (true)** → Devices **d** and **e** are active, while **f** is inactive.  

**Unresolved Alternatives**:  
- **f** might be required in other configurations (e.g., breakout groups), but this case rules it out due to **breakout_groups: false**.  
- **d** and **e** could depend on **large_meeting** alone, but their activation also aligns with **remote_attendees**.  

**Tested Possibility**:  
- **f** is turned off, confirming it is **never required** in this booking’s attributes.  

**Untested Possibility**:  
- **d** and **e** might be required by **presentation** (though **presentation: false** here), but this remains unverified.  

**Conclusion**: The policy is consistent with the observed setup for training, large meetings, and remote attendees, with **f** excluded as unnecessary.
