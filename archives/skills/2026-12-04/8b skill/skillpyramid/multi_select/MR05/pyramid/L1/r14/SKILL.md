---
name: multi-select-mr05-r14
description: |
  Skill: Provisional Room Setup Rule for Training and Remote Attendance with Breakout Groups
---

### Skill: Provisional Room Setup Rule for Training and Remote Attendance with Breakout Groups  
**Applicability**: When `training` is true and `remote_attendees` is true.  
**Rule**: Reuse `device-configuration-breakout-groups` for breakout group setup, then turn on devices `c` and `e`, and turn off device `y`.  

**Evidence**:  
- In the trajectory (R14), `training` and `remote_attendees` were both true. The steps turned on `c` and `e` (rewarded as correct changes) and turned off `y` (also rewarded). This aligns with the observed adjustments.  
- The final state included `a`, `c`, `d`, `e` (but not `y`), suggesting `y` was intentionally disabled.  

**Unresolved Alternative**:  
- The task failed (`task_success`: false), which could imply an untested requirement (e.g., another device like `b` or `f` needing to be on). However, the evidence does not confirm or rule out this possibility.  

**Workflow**  
1. **Check breakout_groups**: [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a and b on, d and x off]  
2. **Activate devices c and e** (if initially off).  
3. **Deactivate device y** (if initially on).  
4. Confirm final states match the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include `a`, `b`, `c`, `e` (but not `y`), and exclude `d` and `x` if `breakout_groups = true`.  
- Reward points are earned for toggling `a` (on), `b` (on), `c` (on), `e` (on), `d` (off), `x` (off), and `y` (off).  

**Constraints / Guardrails**  
- **Depends on** `device-configuration-breakout-groups` when `breakout_groups = true`.  
- **No dependency** on other attributes (`presentation`, `large_meeting`, etc.) unless specified.  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `training` or `large_meeting`).  

**Output**  
- Target device states: `a`, `b`, `c`, `e` are on; `d`, `x`, `y` are off.  
- Ready to proceed with additional configuration for other attributes.
