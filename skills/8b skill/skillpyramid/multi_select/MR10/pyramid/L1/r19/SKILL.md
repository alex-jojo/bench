---
name: multi-select-mr10-r19
description: |
  Provisional Skill: Device Configuration for Remote Training with Breakout Groups
---

### Provisional Skill: Device Configuration for Remote Training with Breakout Groups

**Purpose**  
Provisional skill for configuring devices in remote training sessions with breakout groups, leveraging shared activation/deactivation logic.

**When to Use**  
- `remote_attendees = true`  
- `training = true`  
- `breakout_groups = true`  

**Inputs / Expected Context**  
- Booking attributes: `remote_attendees: true`, `training: true`, `breakout_groups: true`  
- Initial device states may vary  

**Workflow**  
1. [reuse skill: activate-a-b-deactivate-y | when: training = true and breakout_groups = true | provides: a and b on, y off]  
2. If `remote_attendees = true`:  
   - Ensure devices `d`, `f`, and `x` are on  
   - Verify no other devices are active  

**Verification**  
- Confirm `a` and `b` are on (via reused skill)  
- Confirm `y` is off (via reused skill)  
- Confirm `d`, `f`, and `x` are on  
- Ensure no additional devices are active  

**Constraints / Guardrails**  
- Only applies when `remote_attendees = true`, `training = true`, and `breakout_groups = true`  
- Preserves original logic for devices `d`, `f`, and `x`  
- Does not interfere with other attribute combinations  
- Fails if task_success = false due to misconfigured devices
