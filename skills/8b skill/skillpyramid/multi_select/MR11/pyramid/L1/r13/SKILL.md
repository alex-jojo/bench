---
name: multi-select-mr11-r13
description: |
  Skill: Device Requirements for Large Meetings with Presentations and Breakout Groups
---

### Skill: Device Requirements for Large Meetings with Presentations and Breakout Groups  
**Supported Rules:**  
1. **[reuse skill: device-enablement-by-attribute | when: large_meeting = true, presentation = true, breakout_groups = true, remote_attendees = false, training = false | provides: projector, shared whiteboard link, main lighting, door occupancy sign]**  
   - Enables devices based on attributes: `presentation`, `breakout_groups`, and `large_meeting`.  
   - Explicitly excludes `remote_attendees = true` and `training = true` to prevent activation of video conferencing terminal (d) and lectern amplification (e), as confirmed by zero reward for enabling these devices.  

**Applicability:**  
- Applies when `large_meeting = true`, `presentation = true`, and `breakout_groups = true`.  
- **Excludes** `remote_attendees = true` and `training = true` to ensure alignment with historical evidence.  

**Unresolved Alternatives:**  
- **Decorative lights (y)** and **lectern amplification (e)** remain excluded based on evidence (zero reward for enabling `y` and `e`).  

**Evidence Cited:**  
- Trajectory steps 6 and 7 (enabling `e` and `y`) resulted in zero reward, confirming their exclusion.  
- Final `ready()` call failed due to extraneous devices, reinforcing the need to exclude non-essential components.  

**Limitation:**  
This rule applies to the recorded conditions and does not establish a universal "always/never" rule. Alternative configurations (e.g., different venue policies) may require additional devices.
