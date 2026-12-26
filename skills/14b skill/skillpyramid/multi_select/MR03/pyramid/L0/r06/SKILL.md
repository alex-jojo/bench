---
name: multi-select-mr03-r06
description: |
  Provisional Skill for Instance R06
---

### Provisional Skill for Instance R06

**Supported Rules:**  
- **Training sessions** (training=true) require **Projector (c)** and **Video conferencing terminal (d)**.  
  - *Evidence:* Enabled in R06 for presentation and remote attendees.  
- **Remote attendees** (remote_attendees=true) require **Video conferencing terminal (d)**.  
  - *Evidence:* Enabled in R06 for remote access.  
- **Presentation** (presentation=true) requires **Projector (c)**.  
  - *Evidence:* Enabled in R06 for the presentation.  
- **Door occupancy sign (b)** and **Main lighting (a)** are enabled in this case but may be part of a fixed setup policy or depend on other untested attributes (e.g., training sessions).  

**Unresolved Alternatives:**  
- **Main lighting (a)** and **door occupancy sign (b)** might be required by default for all meetings or only under specific conditions (e.g., training sessions). No evidence excludes them, but their necessity in other scenarios is untested.  
- **Breakout groups** (breakout_groups=false) and **group size** (large_meeting=false) do not appear to affect device requirements in this case.  

**Excluded Possibilities:**  
- No evidence supports **Shared whiteboard link (f)** or **Background music (x)** as required here.  
- **Decorative lights (y)** are not enabled and are not part of the successful on-list.  

**Applicability:**  
This rule applies to **training sessions** with **remote attendees** and **presentations**. Alternative explanations (e.g., fixed setup policies) remain possible.  

**Cited Trajectory:**  
- R06: Enabled `c`, `a`, `b`, `d` for a training session with remote attendees and a presentation. Outcome: `task_success=true`.
