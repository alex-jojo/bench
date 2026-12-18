---
name: multi-select-mr08-r17
description: |
  Skill: Device Requirements for Training Sessions with Presentations and Small Groups
---

### Skill: Device Requirements for Training Sessions with Presentations and Small Groups

**Supported Rules:**  
- **Projector (c):** Required for all training sessions with a presentation (confirmed by reward for enabling `c`).  
- **Shared whiteboard link (f):** Required for training sessions (rewarded during enable).  
- **Lectern amplification (e):** Required for presentations (rewarded during enable).  
- **Main lighting (a):** Required for all meetings, including training sessions (enabled and rewarded).  

**Excluded Devices:**  
- **Video conferencing terminal (d):** Not required when `remote_attendees` is false (all attendees in person). The reward for enabling `d` suggests ambiguity, but the final failure implies it was unnecessary.  
- **Door occupancy sign (b):** Not required for small, in-person training sessions.  
- **Decorative lights (y):** Not required for standard training setups.  

**Unresolved Alternatives:**  
- **Video conferencing terminal (d):** The trajectory rewards enabling `d`, but the final failure suggests it may have been an untested possibility. The policy does not explicitly rule out its use for in-person sessions, leaving ambiguity.  

**Evidence:**  
- Trajectory `R17` enabled `d` (rewarded) but failed, indicating it was not part of the required set.  
- All other devices (`c`, `f`, `e`, `a`) align with the attributes (training, presentation, small group).  

**Applicability:**  
This rule applies to training sessions with presentations, small groups, and in-person attendance. It does not apply to large meetings, remote attendees, or breakout groups.  

**Unresolved Cases:**  
- Whether `d` is required for in-person training sessions remains untested, as the outcome does not clarify its necessity.

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: video conferencing terminal]  
2. Enable device `c` (Projector) for all training sessions with a presentation.  
3. Enable device `f` (Shared whiteboard link) for training sessions.  
4. Enable device `e` (Lectern amplification) for presentations.  
5. Enable device `a` (Main lighting) for all meetings, including training sessions.
