---
name: multi-select-mr05-r15
description: |
  Provisional Skill for Instance R15 with lighting/occupancy reuse
---

### Provisional Skill for Instance R15 with lighting/occupancy reuse

**Supported Rules:**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in this case).  
- **Lectern amplification (e)** is required for `training` sessions (confirmed by successful inclusion here).  
- **Main lighting (a)** and **door occupancy sign (b)** are now delegated to the `enable-main-lighting-and-door-occupancy-for-large-meetings` skill when `large_meeting = true` (per the shared part pattern).  

**Applicability:**  
This configuration applies when:  
- `training` is true,  
- `remote_attendees` is true,  
- `large_meeting` is false,  
- `breakout_groups` is false,  
- `presentation` is false.  

**Unresolved Alternatives:**  
- The necessity of **main lighting (a)** and **door occupancy sign (b)** is now explicitly tied to the `enable-main-lighting-and-door-occupancy-for-large-meetings` skill's condition (`large_meeting = true`).  
- No evidence rules out other devices (e.g., `f` for shared whiteboards or `x` for background music) in similar scenarios.  

**Cited Evidence:**  
- Trajectory R15 successfully enabled `a`, `b`, `d`, and `e` under the given conditions.  
- The outcome `task_success: true` confirms this combination as valid for the described scenario.  

## Workflow
[reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting = true | provides: enables devices a and b]
4. Enable device `d` (Video conferencing terminal) when `remote_attendees` is true  
5. Enable device `e` (Lectern amplification) when `training` is true  

## Constraints / Guardrails
- Only applies when `training = true`, `remote_attendees = true`, `large_meeting = false`, `breakout_groups = false`, and `presentation = false`  
- Assumes `enable-main-lighting-and-door-occupancy-for-large-meetings` will handle lighting/occupancy requirements when `large_meeting = true`  
- Cannot be used as a standalone solution for meetings with other specific requirements
