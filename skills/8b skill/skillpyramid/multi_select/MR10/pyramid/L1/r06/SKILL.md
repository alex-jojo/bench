---
name: multi-select-mr10-r06
description: |
  Device Configuration for Large Meetings with Breakout Groups
---

### Device Configuration for Large Meetings with Breakout Groups  
**Purpose**  
Provisional skill for configuring devices in large meetings with breakout groups, reusing shared activation logic for devices 'a' and 'b' and deactivation of 'y'.

**When to Use**  
- `large_meeting` is true  
- `breakout_groups` is true  

**Inputs / Expected Context**  
- Booking attributes: `large_meeting: true`, `breakout_groups: true`  
- Initial device states may vary  

**Workflow**  
1. [reuse skill: activate-a-b-deactivate-y | when: breakout_groups is true | provides: device 'a' and 'b' on, device 'y' off]  
2. Turn off device **c** if it is on  
3. Turn off device **x** if it is on  

**Verification**  
- Confirm `a` and `b` are on (via reused skill)  
- Confirm `y` is off (via reused skill)  
- Confirm `c` and `x` are off  

**Constraints / Guardrails**  
- Only applies when both `large_meeting` and `breakout_groups` are true  
- Does not modify devices 'd', 'f', or other unlisted equipment  
- Preserves existing rules for other attribute combinations  

**Output**  
- Devices 'a' and 'b' are on  
- Device 'y' is off  
- Devices 'c' and 'x' are off
