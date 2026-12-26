---
name: multi-select-mr07-r06
description: |
  Skill for configuring devices in training, large meetings, and breakout groups with explicit device state overrides
---

### Skill: Device Configuration for Training, Large Meeting, and Breakout Groups

**Purpose**  
Configures devices for bookings with training, large meetings, and breakout groups, including explicit overrides for conflicting device states.

**When to Use**  
This skill applies when `training: true`, `large_meeting: true`, and `breakout_groups: true`, with `remote_attendees: false`.

**Inputs / Expected Context**  
- Booking attributes: `training: true`, `large_meeting: true`, `breakout_groups: true`, `remote_attendees: false`  
- Initial device state may include unintended `b` and `c` devices that must be explicitly turned off.

**Workflow**  
1. When `presentation` is true:  
   - Turn `e` on (projector)  
2. When `training` is true:  
   - Turn `f` on (training equipment)  
3. When `breakout_groups` is true:  
   - [reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups is true | provides: ensures a and b are on]  
   - Turn `x` on (breakout room equipment)  
4. When `large_meeting` and `breakout_groups` are both true:  
   - Turn `b` and `c` off (conflicting devices)  

**Verification**  
- Confirm `e`, `f`, and `x` are on  
- Confirm `b` and `c` are off when `large_meeting` and `breakout_groups` are true  
- No other devices should be altered unless required by separate rules  

**Constraints / Guardrails**  
- Explicitly overrides `b` and `c` states when `large_meeting` and `breakout_groups` are true  
- Does not handle device states for other attributes like `presentation` or `remote_attendees`  
- Requires `breakout_groups` to be true for the shared skill to activate  

**Output**  
- `e`, `f`, and `x` are on  
- `b` and `c` are off when `large_meeting` and `breakout_groups` are true
