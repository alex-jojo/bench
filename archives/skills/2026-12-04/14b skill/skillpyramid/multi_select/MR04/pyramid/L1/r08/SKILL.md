---
name: multi-select-mr04-r08
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

### Provisional Skill for Room Setup with Breakout Group Delegation

**Supported Rules:**  
- **Devices `a` and `b` are required when both `remote_attendees` and `training` are true.**  
  *Evidence:* In trajectory **R08**, `remote_attendees` and `training` were both true, and devices `a` and `b` were turned on (initially off for `a` and `b`, rewarded for toggling).  
- **Devices `d` and `e` are required for `large_meeting` when `breakout_groups` is false.**  
  *Evidence:* `large_meeting` was true and `breakout_groups` was false in **R08**, and `d`/`e` remained on (initially on, no toggle needed).  

**Unresolved Alternatives:**  
- **Device `f` is not required when `presentation` is false.**  
  *Observation:* `presentation` was false in **R08**, and `f` was turned off (initially on, rewarded for toggling). However, this could also depend on other attributes (e.g., `breakout_groups` or `training`).  
- **Other attribute combinations may affect device states.**  
  *Example:* No data confirms whether `a` or `b` are required for `large_meeting` or `training` alone.  

**Excluded Possibilities:**  
- **Device `f` is not required when `breakout_groups` is false.**  
  *Observation:* In **R08**, `breakout_groups` was false, and `f` was turned off. This aligns with the exclusion, but further testing is needed to confirm.  

**Applicability:**  
This skill applies to bookings with `remote_attendees` and `training` true, `large_meeting` true, and `breakout_groups` false. It does not generalize to cases where these attributes differ (e.g., `presentation` true, `breakout_groups` true).  

**Citations:**  
- Trajectory **R08** (task_success: true) confirms the above rules and exclusions.

## Workflow
1. Check if `remote_attendees` and `training` are both true. If so, ensure devices `a` and `b` are on.
2. Check if `large_meeting` is true and `breakout_groups` is false. If so, ensure devices `d` and `e` are on.
3. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f on]
4. Confirm device states match the target configuration.

## Constraints / Guardrails
- This rule only applies when `remote_attendees` and `training` are both true, or when `large_meeting` is true and `breakout_groups` is false.
- The breakout_groups condition is delegated to the `breakout-groups-enable-f` skill.
- Other attributes (presentation, remote_attendees, training, large_meeting) do not affect the breakout_groups-specific requirement for device f.
