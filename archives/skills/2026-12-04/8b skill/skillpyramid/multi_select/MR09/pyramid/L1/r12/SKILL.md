---
name: multi-select-mr09-r12
description: |
  Provisional Skill: Device Configuration for Training and Presentation with Breakout Group Handling
---

### Provisional Skill: Device Configuration for Training and Presentation with Breakout Group Handling  
**Supported Rules:**  
1. **Training Session (training: true):** Requires devices `b`, `d`, and `e` to be on.  
2. **Presentation (presentation: true):** Requires devices `a` and `c` to be on.  
3. **Exclusion of Unrelated Devices:** Devices `f` and `y` are explicitly turned off.  

**Applicability:**  
- Applies when `training: true`, `presentation: true`, `remote_attendees: false`, `large_meeting: false`, and `breakout_groups: false`.  
- Also applies when `breakout_groups: true` (via reuse of device-x-off-breakout-groups).  

**Workflow:**  
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups: true | provides: device x off state]  
2. If `training: true`, turn on devices `b`, `d`, and `e`.  
3. If `presentation: true`, turn on devices `a` and `c`.  
4. Turn off devices `f` and `y` explicitly.  
5. Confirm all required devices are on and others are off before calling `ready()`.  

**Verification:**  
- Confirm device x is off when `breakout_groups: true` (via reuse reference).  
- Validate devices `a`, `b`, `c`, `d`, and `e` are on for training/presentation.  
- Ensure `f` and `y` are off as per policy.  

**Constraints / Guardrails:**  
- Only applies when `training: true` or `presentation: true`.  
- `device-x-off-breakout-groups` is invoked exclusively when `breakout_groups: true`.  
- Assumes device x is part of the device catalog and compatible with the policy.  

**Output:**  
- Devices `a`, `b`, `c`, `d`, and `e` are on for training/presentation.  
- Device x is off when `breakout_groups: true`.  
- Devices `f` and `y` are explicitly off.
