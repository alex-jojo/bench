---
name: multi-select-mr10-r10
description: |
  Configures devices for training sessions with specific presentation and remote attendance requirements
---

### Skill:  
**Rule:** When `training` is true, `presentation` is true, `remote_attendees` is true, and `breakout_groups` is true, set devices **a**, **b**, **c**, **d**, and **x** to **on**. All other devices should be off.  

**Applicability:**  
- This rule applies to the booking in **R10** (training: true, presentation: true, remote_attendees: true).  
- The initial state had **x** on, but it was turned off during the steps, leading to task failure. The final on-list (**a**, **b**, **c**, **d**) omitted **x**, which may have been required.  

**Workflow:**  
1. [reuse skill: activate-a-b-deactivate-y | when: training and breakout_groups are true | provides: a and b on, y off]  
2. Turn on device **c** if it is off  
3. Turn on device **d** if it is off  
4. Turn on device **x** if it is off  
5. Turn off all other devices  

**Verification:**  
- Confirm `a`, `b`, `c`, `d`, and `x` are on  
- Confirm all other devices are off  

**Constraints / Guardrails:**  
- Only applies when `training`, `presentation`, `remote_attendees`, and `breakout_groups` are all true  
- Preserves existing rules for other attribute combinations  
- Does not modify devices outside the specified set  

**Output:**  
- Devices **a**, **b**, **c**, **d**, and **x** are on  
- All other devices are off
