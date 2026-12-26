---
name: multi-select-mr09-r11
description: |
  Skill: Device State Rules for Large Meetings and Breakout Groups with Device X Management
---

### Skill: Device State Rules for Large Meetings and Breakout Groups with Device X Management

**Supported Rules:**
1. **Large Meeting (large_meeting = true):** Devices `f` and `y` should be **on**. Turning them off (as in R11) leads to task failure, suggesting they are required for large gatherings.  
   - *Evidence:* In R11, turning off `f` and `y` (initially on) resulted in a failed task (`task_success`: false). The policy likely mandates these devices for large meetings.  
   - *Applicability:* Only when `large_meeting` is true.  

2. **Breakout Groups (breakout_groups = true):** Devices `a`, `b`, and `c` should be **on**. These were the final on-state devices in R11, but the task failed, implying additional requirements.  
   - *Evidence:* The final on-list (`a`, `b`, `c`) matched the target state for these devices, yet the task failed. This suggests other devices (e.g., `f`, `y`) or configuration rules (e.g., group-specific setups) are required.  
   - *Applicability:* Only when `breakout_groups` is true.  

**Unresolved Alternatives:**  
- **Device `f`/`y` necessity:** While their deactivation in R11 caused failure, the policy might require them only under specific sub-conditions (e.g., combined with `training` or `remote_attendees`).  
- **Breakout Group Configuration:** The final on-list (`a`, `b`, `c`) might not suffice for breakout groups, requiring additional devices or state changes.  

**Excluded Possibility:**  
- **Never require `f`/`y` for large meetings:** R11’s failure rules this out.  
- **Always require `a`, `b`, `c` for breakout groups:** The task failure in R11 indicates this is insufficient.  

**Limitation:** A single episode cannot confirm universal rules. Further testing with varying attributes (e.g., `training` = true) is needed to resolve ambiguities.  

*Cites:* Trajectory R11, steps 2–4 (device toggles), and final `task_success`: false.

## Workflow
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
2. If `large_meeting` is true:  
   - Ensure devices `f` and `y` are on.  
   - If either is off, set them to on.  
3. If `breakout_groups` is true:  
   - Ensure devices `a`, `b`, and `c` are on.  
   - If any are off, set them to on.  

## Verification
- Confirm device x is off in the final on-list (when `breakout_groups` is true).  
- Confirm devices `f` and `y` are on (when `large_meeting` is true).  
- Confirm devices `a`, `b`, and `c` are on (when `breakout_groups` is true).  

## Constraints / Guardrails
- Only applies when `large_meeting` or `breakout_groups` attributes are true.  
- Does not affect other devices or attributes.  
- Assumes devices `f`, `y`, `a`, `b`, `c`, and `x` are part of the device catalog.  
- Device x management is delegated to the `device-x-off-breakout-groups` skill.  

**Output**  
- Device x is off (when `breakout_groups` is true).  
- Devices `f` and `y` are on (when `large_meeting` is true).  
- Devices `a`, `b`, and `c` are on (when `breakout_groups` is true).
