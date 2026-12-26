---
name: multi-select-mr10-r14
description: |
  Skill for configuring remote/large meetings with training breakout logic reuse
---

### Skill for Configuring Remote/Large Meetings with Training Breakout Logic Reuse  
**Rules:**  
- **Projector (a)** is required when `remote_attendees` is true.  
- **Main display (d)** is required when `large_meeting` is true.  
- **Other devices (b, y)** are off in this scenario.  
- **Shared training breakout logic** (from `activate-a-b-deactivate-y`) applies when `training` and `breakout_groups` are both true.  

**Applicability:**  
- The booking attributes (`remote_attendees: true`, `large_meeting: true`) activate the projector (a) and main display (d).  
- Devices **b** and **y** were initially on but were turned off during the steps, earning a reward for correcting their state.  

**Workflow**  
1. [reuse skill: activate-a-b-deactivate-y | when: training is true and breakout_groups is true | provides: a and b on, y off]  
2. If not, turn on device **a** if it is off (for `remote_attendees: true`).  
3. Turn on device **d** if it is off (for `large_meeting: true`).  
4. Turn off device **b** if it is on.  
5. Turn off device **y** if it is on.  

**Verification**  
- Confirm `a` and `b` are on when `training` and `breakout_groups` are true.  
- Confirm `y` is off when `training` and `breakout_groups` are true.  
- Confirm `a` and `d` are on when `remote_attendees` and `large_meeting` are true.  
- Confirm `b` and `y` are off in other scenarios.  

**Constraints / Guardrails**  
- Only applies when `remote_attendees` and `large_meeting` are true (or `training` and `breakout_groups` are true).  
- Does not modify other devices (e.g., 'x', 'f').  
- Preserves existing rules for other attribute combinations.  
- Reuses `activate-a-b-deactivate-y` when applicable.
