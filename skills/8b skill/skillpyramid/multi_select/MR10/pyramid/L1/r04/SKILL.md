---
name: multi-select-mr10-r04
description: |
  Skill: Device Configuration Based on Booking Attributes with Reused Logic
---

### Skill: Device Configuration Based on Booking Attributes  
**Supported Rules:**  
1. **Training sessions (training = true)** require devices **a, b, d** to be **on**.  
   - *Evidence:* The booking had `training: true`, and devices `a`, `b`, and `d` were turned on in the trajectory. These devices were initially off and required activation.  
2. **Breakout groups (breakout_groups = true)** require devices **e, f, y** to be **off**.  
   - *Evidence:* The booking had `breakout_groups: true`, and devices `e`, `f`, and `y` were turned off in the trajectory. These devices were initially on and required deactivation.  

**Applicability:**  
- The rules apply when **training = true** and **breakout_groups = true**.  
- Devices **a, b, d** are explicitly required to be **on** under these conditions.  
- Devices **e, f, y** are explicitly required to be **off** under these conditions.  

**Unresolved Alternatives:**  
- **Large_meeting = true** (also present in the booking) may influence device states, but no evidence in this trajectory confirms or denies its role.  
- Other attribute combinations (e.g., `remote_attendees` or `presentation`) could theoretically affect device settings, but this instance does not provide data to test these possibilities.  

**Citation:**  
- Trajectory `R04` shows devices `a`, `b`, and `d` were activated and `e`, `f`, and `y` were deactivated, aligning with the booking attributes `training: true` and `breakout_groups: true`. The final `ready()` call confirmed success.  

**Note:** This skill is specific to the observed attributes and devices in this instance. Generalization requires further data.

## Workflow  
1. [reuse skill: activate-a-b-deactivate-y | when: training is true and breakout_groups is true | provides: a and b on, y off]  
2. If `training` is true:  
   - Turn on device **d** if it is off  
3. If `breakout_groups` is true:  
   - Turn off device **e** if it is on  
   - Turn off device **f** if it is on  

## Verification  
- Confirm `a` and `b` are on (via reused skill)  
- Confirm `d` is on (if training is true)  
- Confirm `e` and `f` are off (if breakout_groups is true)  
- Confirm `y` is off (via reused skill)  

## Constraints / Guardrails  
- Only applies when **training = true** and **breakout_groups = true** for the reused skill  
- Does not modify other devices (e.g., 'x', 'z')  
- Preserves existing rules for other attribute combinations  
- Reused skill handles `a`, `b`, and `y` states explicitly
