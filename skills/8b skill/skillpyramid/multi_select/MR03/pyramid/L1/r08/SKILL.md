---
name: multi-select-mr03-r08
description: |
  Skill: Device Configuration for Large Meetings with Remote Attendees and Presentations
---

### Skill: Device Configuration for Large Meetings with Remote Attendees and Presentations

**Supported Rules:**  
- **Required Devices:**  
  - `a` (Main lighting): Enabled for visibility in large meetings.  
  - `b` (Door occupancy sign): Enabled to indicate room usage for large groups.  
  - `c` (Projector): Enabled for presentations.  
  - `d` (Video conferencing terminal): Enabled for remote attendees.  
  - `e` (Lectern amplification): Enabled for audio support during presentations.  
- **Excluded Device:**  
  - `f` (Shared whiteboard link): Not required here, as breakout groups are false and the presentation is not collaborative in this context.  

**Applicability:**  
This rule applies when:  
- `large_meeting` is true,  
- `remote_attendees` is true,  
- `presentation` is true,  
- `breakout_groups` is false.  

**Unresolved Alternatives:**  
- **Possibility:** Shared whiteboard link (`f`) might be required in scenarios with breakout groups or collaborative tasks.  
- **Evidence Rules Out:** In this case, `f` was rewarded 0 (unnecessary) and caused task failure when included, indicating it is not required for the described conditions.  

**Cited Evidence:**  
- Trajectory `R08`: Enabling `f` yielded a reward of 0, confirming it is unnecessary.  
- Final `ready()` call included `f`, leading to task failure despite correct devices (`a`, `b`, `c`, `d`, `e`).  

**Limitation:**  
This rule does not generalize to all scenarios (e.g., training sessions or breakout groups).

[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: large_meeting=true, remote_attendees=true, presentation=true, breakout_groups=false | provides: conditional device enablement]
