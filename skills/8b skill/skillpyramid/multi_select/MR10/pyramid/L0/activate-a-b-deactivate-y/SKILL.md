---
name: activate-a-b-deactivate-y
description: |
  Ensures devices 'a' and 'b' are on and device 'y' is off for training sessions with breakout groups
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
1. Turn on device **a** if it is off  
2. Turn on device **b** if it is off  
3. Turn off device **y** if it is on  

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

[reuse skill: activate-a-b-deactivate-y | when: training and breakout_groups | provides: device state enforcement]
