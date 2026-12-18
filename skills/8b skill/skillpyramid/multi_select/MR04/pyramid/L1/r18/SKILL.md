---
name: multi-select-mr04-r18
description: |
  Manages device requirements for small in-person meetings with breakout groups, delegating main lighting to a shared skill
---

### Skill:  
For a small group (large_meeting = false), in-person attendance (remote_attendees = false), no training (training = false), no presentation (presentation = false), and breakout groups (breakout_groups = true), the required devices are **b (Door occupancy sign)** and **f (Shared whiteboard link)**.  

### Evidence:  
- **Device b (Door occupancy sign)** was enabled and confirmed as required (reward = 1), aligning with in-person attendance.  
- **Device f (Shared whiteboard link)** was enabled, supporting collaboration during breakout groups (breakout_groups = true).  

### Excluded Possibilities:  
- **Projector (c)** and **Video conferencing terminal (d)** were not enabled, consistent with no presentation (presentation = false) and no remote attendees (remote_attendees = false).  
- **Lectern amplification (e)** and **Decorative lights (y)** were omitted, with no evidence supporting their necessity in this context.  

### Applicability:  
This rule applies only to the specific combination of attributes in this instance. A single example cannot establish universal rules (e.g., "always" or "never" for devices like a or b).

## Workflow
1. [reuse skill: main-lighting-enabling | when: meeting setup | provides: main lighting]
2. Enable device `b` (Door occupancy sign) for in-person attendance.
3. Enable device `f` (Shared whiteboard link) to support breakout group collaboration.
4. Confirm activation via system status check.

## Verification
- Main lighting (a) must be in the on-list via the shared skill.
- Door occupancy sign (b) and Shared whiteboard link (f) must be in the on-list after execution.
- No additional devices or conditions are required for this skill.

## Constraints / Guardrails
- Relies on the universal main-lighting-enabling skill for device `a`.
- Cannot be combined with other skills due to its specific attribute requirements.
- Assumes the shared skill handles device `a` unconditionally.

## Output
The on-list must include device `a` (Main lighting) and devices `b` (Door occupancy sign) and `f` (Shared whiteboard link) as confirmed, enabled devices.
