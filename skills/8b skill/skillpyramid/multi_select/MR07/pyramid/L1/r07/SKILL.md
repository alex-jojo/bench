---
name: multi-select-mr07-r07
description: |
  Skill that delegates device requirements to attribute-to-device-mappings for meeting attributes
---

**Skill: Device Requirements Based on Meeting Attributes**  
**Rules:**  
[reuse skill: attribute-to-device-mappings | when: presentation, remote_attendees, breakout_groups, large_meeting, training | provides: device requirements based on attributes]

**Applicability:**  
- This skill applies to scenarios matching the attributes in R07.  
- **Excluded Alternatives:**  
  - The **door occupancy sign (b)** is enabled despite no explicit policy link to `large_meeting`, but the task success validates its inclusion.  
  - **Background Music (x)** and **Decorative Lights (y)** are not required here, as they are not tied to the active attributes.  
- **Unresolved Cases:**  
  - Whether **door occupancy sign (b)** is strictly tied to `large_meeting` or a general room-use policy.  
  - Whether **lectern amplification (e)** is redundant with **projector (c)** in breakout groups, but the trajectory includes both.  

**Evidence:**  
- Trajectory R07’s successful final on-list includes all devices linked to the active attributes.  
- Rewards for each enabled device (steps 1–6) confirm correct inclusion.  
- **Rule Limitation:** No device is tied to more than two attributes (e.g., `large_meeting` requires both lighting and door sign).  

**Note:** This skill depends on the `attribute-to-device-mappings` skill to determine device requirements based on meeting attributes.
