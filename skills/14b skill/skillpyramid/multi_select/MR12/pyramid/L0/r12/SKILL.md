---
name: multi-select-mr12-r12
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**
- When **presentation** and **training** are both true, devices **a**, **b**, and **c** must be on.  
  - *Evidence:* In trajectory **R12**, these devices were activated to achieve a successful setup under the same conditions.  
- Devices **f** and **y** are off when **remote_attendees** is false and **breakout_groups** is false.  
  - *Evidence:* These devices were turned off in **R12** under the given conditions, contributing to the successful outcome.  

**Applicability:**  
This rule applies to bookings with **presentation = true**, **training = true**, **remote_attendees = false**, and **breakout_groups = false**.  

**Unresolved Alternatives:**  
- It is unclear whether **a** or **c** are always required (independent of attributes) or only under specific combinations (e.g., training + presentation).  
- The role of **large_meeting** (false in this case) in device configuration remains untested.  
- No evidence confirms whether **b** is tied to **presentation** alone, **training** alone, or their conjunction.  

**Excluded Possibilities:**  
- **f** and **y** being required in this scenario are ruled out by the successful outcome after turning them off.  
- A setup relying solely on the initial state (**a**, **c**, **f**, **y**) is invalid here, as modifying **f** and **y** was necessary.  

**Citations:**  
- Trajectory **R12** (steps 1–4, task_success = true).  
- Final on-list: **["a", "b", "c"]**.
