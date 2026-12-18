---
name: multi-select-mr08-r09
description: |
  Skill: Device Enablement for Large Meetings with Remote Attendees and Breakout Groups
---

### Skill: Device Enablement for Large Meetings with Remote Attendees and Breakout Groups

**Supported Rules:**  
- [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: Video conferencing terminal (d)]  
- **Breakout Groups (true):** Enable `f` (Shared whiteboard link) for collaborative group work.  
- **Large Meeting (true):** Enable `a` (Main lighting) and `b` (Door occupancy sign) to manage spatial needs and room availability.  
- **Breakout Groups (true) + Large Meeting (true):** Enable `e` (Lectern amplification) to ensure audio clarity across multiple groups.  

**Applicability:**  
This rule applies when all three conditions are met: `large_meeting = true`, `remote_attendees = true`, and `breakout_groups = true`.  

**Unresolved Alternatives:**  
- The inclusion of `e` (Lectern amplification) may depend on untested scenarios (e.g., whether breakout groups require distinct audio setups).  
- `b` (Door occupancy sign) could be enabled for remote attendees alone, but the trajectory confirms its necessity for large groups.  

**Evidence:**  
- Trajectory `R09` enabled `b`, `a`, `d`, `f`, and `e` successfully, with a final `ready()` call confirming the correct configuration.  
- Rewards (points 1–5) validate each step as correct, aligning with the rule's logic.  

**Excluded Possibilities:**  
- `c` (Projector) and `x` (Background music) are explicitly excluded due to the absence of a presentation (`presentation = false`) and no mention of ambient sound.  
- `y` (Decorative lights) is not required, as the focus is on functional lighting (`a`) for large groups.  

**Limitations:**  
This rule is specific to the combination of `large_meeting`, `remote_attendees`, and `breakout_groups`. Other scenarios (e.g., small groups with remote attendees) may require different device sets.
