---
name: multi-select-mr01-r07
description: |
  Configures devices for large meetings with breakout groups using shared attribute-driven logic
---

### Skill: Device Configuration for Large Meetings with Breakout Groups

**Supported Rules:**  
- **Trigger:** When **large_meeting** and **breakout_groups** are both true  
- **Reuses:** [reuse skill: attribute-driven-device-configuration | when: large_meeting and breakout_groups are true | provides: attribute-driven device configuration]  

**Applicability:**  
This rule applies when **large_meeting** and **breakout_groups** are both true. It delegates core device state adjustments to the shared skill while retaining task-specific overrides for breakout group dynamics (e.g., explicit deactivation of devices f/y in r04, handling presentation/remote_attendees in r16).  

**Key Takeaway:**  
This trajectory confirms that the shared skill correctly configures devices `a`, `b`, and `e` to be on, while `d`, `f`, and `y` are off. Task-specific overrides for breakout group workflows are preserved in this skill.
