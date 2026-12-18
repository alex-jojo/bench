---
name: multi-select-mr03-r12
description: |
  Provisional Skill: Device Requirements for Training with Remote Attendees, Presentation, and Breakout Groups using shared rules
---

### Provisional Skill: Device Requirements for Training with Remote Attendees, Presentation, and Breakout Groups using shared rules

**Established Rules:**
- [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: training, remote_attendees, presentation, breakout_groups | provides: attribute-driven device configuration]

**Evidence Rules Out:**
- **Lectern amplification (e)** and **background music (x)** are unnecessary. Enabling them earned 0 reward, indicating they are not required for the given conditions.  
- **Main lighting (a)** may not be required, as its inclusion did not contribute to the final reward and the task failed despite its presence.  

**Unresolved Alternatives:**
- **Main lighting (a)**: The policy does not explicitly link lighting to any attribute, and its inclusion was not rewarded. However, it could be a default requirement in some setups.  

**Trajectory Evidence:**  
- Steps 1–4 enabled devices `b`, `d`, `c`, and `f` (all rewarded), aligning with the conditions.  
- Steps 5–7 added `a`, `e`, and `x` (no reward), suggesting they are not required.  
- The final `ready()` call failed, likely due to including unnecessary devices (`a`, `e`, `x`).  

**Applicability:**  
This skill applies to training sessions with remote attendees, presentations, and breakout groups. It does not generalize to all scenarios (e.g., large meetings or non-training sessions).  

**Citations:**  
- Trajectory R12: Steps 1–4 (rewarded devices), steps 6–7 (unrewarded devices), and final outcome (task failure).
