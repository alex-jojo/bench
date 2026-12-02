---
name: configure-training-breakout-groups
description: |
  Ensures devices 'a' and 'b' are on and device 'y' is off when training and breakout_groups are true, by reusing the shared configuration logic
---

### Device Configuration for Training and Breakout Groups

**Purpose**  
Enforce device states for training sessions with breakout groups: activate 'a' and 'b', deactivate 'y'.

**When to Use**  
- `training` is true  
- `breakout_groups` is true  

**Inputs / Expected Context**  
- Booking attributes: `training: true`, `breakout_groups: true`  
- Initial device states may vary  

**Workflow**  
[reuse skill: activate-a-b-deactivate-y | when: training is true and breakout_groups is true | provides: device state enforcement for training breakout groups]  
- The shared configuration logic handles device activation/deactivation  

**Verification**  
- Confirm `a` and `b` are on  
- Confirm `y` is off  

**Constraints / Guardrails**  
- Only applies when both `training` and `breakout_groups` are true  
- Does not modify other devices (e.g., 'd', 'x', 'f')  
- Preserves existing rules for other attribute combinations  

**Output**  
- Devices 'a' and 'b' are on  
- Device 'y' is off
