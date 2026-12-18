---
name: device-requirements-training-presentations-breakout-groups
description: |
  Skill: Device Requirements for Training Sessions with Presentations and Breakout Groups
---

### Skill: Device Requirements for Training Sessions with Presentations and Breakout Groups  

**Supported Rules:**  
1. **Training sessions** (training = true) require **[reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]** for audio support during presentations.  
2. **Presentations** (presentation = true) necessitate **projector (c)** and **[reuse skill: main-lighting | when: training | provides: main lighting]** for visibility.  
3. **Breakout groups** (breakout_groups = true) may imply collaboration tools, but **shared whiteboard link (f)** is not required here, as the trajectory does not include it.  
4. **Small groups** (large_meeting = false) do not require **video conferencing terminal (d)** or **door occupancy sign (b)** for in-person attendance.  

**Applicability:**  
- **[reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support], b (Door occupancy sign), c (Projector)** are required for this scenario.  
- **Device f (Shared whiteboard link)** is untested here; its necessity depends on breakout group collaboration methods not specified in the request.  

**Unresolved Alternatives:**  
- The absence of **f** in the successful trajectory does not confirm it is *never* required, as breakout group needs may vary.  
- **Device b (Door occupancy sign)** is enabled, but its necessity for small in-person groups is not explicitly tied to any attribute, leaving room for alternative interpretations.  

**Cited Evidence:**  
- Trajectory R08: Enabled **[reuse skill: main-lighting | when: training | provides: main lighting], b, c** with success, excluding **f** and **d**.  
- Policy: Devices are evaluated per attributes, not names, and training sessions prioritize audio/visual tools.
