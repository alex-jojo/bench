---
name: multi-select-mr07-r07
description: |
  Device Configuration Based on Booking Attributes with Shared Reuse
---

### Skill: Device Configuration Based on Booking Attributes with Shared Reuse

**Purpose**  
Configures room devices based on booking attributes, reusing a shared operation for breakout group activation.

**When to Use**  
This skill applies when configuring devices for meetings with specific attributes like `presentation`, `remote_attendees`, or `breakout_groups`.

**Inputs / Expected Context**  
- Booking attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`).  
- Current room state with devices a, b, c, d, e, f, y.  

**Workflow**  
1. [reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups: true | provides: a and b on]  
2. If `presentation` and `remote_attendees` are true, turn on device **c**.  
3. If `remote_attendees` is true, turn on device **d**.  
4. If `presentation` is true, turn on device **e**.  
5. Turn off device **f** explicitly.  
6. If `breakout_groups` is false, ensure device **y** is off.  

**Verification**  
- Confirm devices **a** and **b** are on when `breakout_groups` is true (via shared skill).  
- Ensure device **c** is on when `presentation` and `remote_attendees` are true.  
- Validate device **d** is on for `remote_attendees`, **e** for `presentation`, **f** is off, and **y** is off when `breakout_groups` is false.  

**Constraints / Guardrails**  
- Relies on `enable-devices-a-b-for-breakout-groups` for **a** and **b** activation.  
- Does not handle device states for `training` or `large_meeting`.  
- Maintains explicit control over **c**, **d**, **e**, **f**, and **y**.  

**Output**  
- Devices **a** and **b** are on when `breakout_groups` is true.  
- Other devices are configured based on their respective attributes.
