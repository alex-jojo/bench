---
name: multi-select-mr09-r19
description: |
  Training with Presentation Requires Projector, Video Conferencing, Amplification, and Additional Devices
---

**Skill: Training with Presentation Requires Projector, Video Conferencing, Amplification, and Additional Devices**

**Rules and Applicability**  
- **Required Devices**: `c` (Projector), `d` (Video Conferencing Terminal), `e` (Lectern Amplification) are enabled when:  
  - `training` is true,  
  - `presentation` is true,  
  - `large_meeting` is true,  
  - `breakout_groups` is false.  

**Evidence from Trajectory R19**  
- The successful setup enabled these devices for a training session with a presentation, a large group, and no breakout groups. The final `ready()` call confirmed the correct configuration (points 5/5).  
- **Excluded Possibility**: The video conferencing terminal (`d`) was enabled despite `remote_attendees` being false, suggesting it is required for training sessions regardless of remote attendance.  

**Caveats**  
- This rule applies to training sessions with presentations and large groups. Other scenarios (e.g., small meetings, no presentation) may require different devices.  
- The inclusion of `d` (Video Conferencing Terminal) for in-person-only sessions remains untested but was validated in this case.  

**Cited Observations**  
- Trajectory R19: Enabled `c`, `d`, `e` and achieved `task_success`.  
- Policy: Devices are evaluated based on attributes, not names.

## Workflow
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: main lighting and door sign]  
2. If `training` is true and `presentation` is true:  
   a. Enable `c` (Projector) for visual content display.  
   b. Enable `d` (Video Conferencing Terminal) for remote participation.  
   c. Enable `e` (Lectern Amplification) for audio reinforcement.  
3. If `breakout_groups` is false:  
   a. Confirm no additional group-specific devices are required.  

## Verification  
- Confirm `a` and `b` are enabled via the reused `large-meeting-foundational-devices` skill.  
- Ensure `c`, `d`, and `e` are enabled only when `training`, `presentation`, and `breakout_groups` conditions are met.  

## Constraints / Guardrails  
- Only applies when `training` and `presentation` are true.  
- Does not override the `large_meeting` base requirement but adds session-specific devices.  
- `breakout_groups` being false is explicitly required to exclude group-specific configurations.  

## Output  
- `a` and `b` enabled via `large-meeting-foundational-devices` for large meetings.  
- `c`, `d`, and `e` enabled for training sessions with presentations and no breakout groups.
