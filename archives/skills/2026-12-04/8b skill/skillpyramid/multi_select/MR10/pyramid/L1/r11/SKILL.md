---
name: multi-select-mr10-r11
description: |
  Configures devices for training/large meetings using shared breakout logic
---

### Device Configuration for Training and Large Meetings

**Purpose**  
Sets up devices for training sessions and large meetings, reusing breakout group logic for device states.

**When to Use**  
- `training` is true  
- `large_meeting` is true  
- `presentation` is true  
- `remote_attendees` is false and `breakout_groups` is false  

**Inputs / Expected Context**  
- Booking attributes: `training`, `large_meeting`, `presentation`, `remote_attendees`, `breakout_groups`  
- Initial device states may vary  

**Workflow**  
1. **Presentation Check**: If `presentation` is true, ensure device **a** is on  
2. **Remote/Group Check**: If `remote_attendees` is false and `breakout_groups` is false, turn off devices **c**, **f**, and **y**  
3. **Training/Large Meeting**: If `training` and `large_meeting` are true:  
   [reuse skill: activate-a-b-deactivate-y | when: `training` is true and `breakout_groups` is true | provides: device 'a' and 'b' on, device 'y' off]  
4. **Device d/e**: If `training` and `large_meeting` are true, ensure devices **d** and **e** are on  

**Verification**  
- Confirm `a` is on (from presentation or reused logic)  
- Confirm `c`, `f`, and `y` are off (when applicable)  
- Confirm `d` and `e` are on (for training/large meetings)  
- Confirm `b` is on (from reused logic when applicable)  

**Constraints / Guardrails**  
- Only applies to bookings with `training` and `large_meeting` true  
- Delegates breakout group logic to narrower skill `activate-a-b-deactivate-y`  
- Preserves rules for other attribute combinations  
- Does not modify devices outside specified logic  

**Output**  
- Devices **a**, **d**, and **e** are on (when applicable)  
- Devices **c**, **f**, and **y** are off (when applicable)  
- Devices **b** follows reused logic for training and breakout groups
