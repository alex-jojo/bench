---
name: multi-select-mr02-r06
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

### Provisional Skill for Room Setup with Breakout Group Delegation

**Supported Rules (Evidence-Based):**  
- **Turn off device `c`** when `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all true.  
  - *Evidence:* In trajectory R06, `c` was initially on but turned off (rewarded +1), suggesting it is not required under these conditions.  
- **Turn on devices `d`, `e`, and `f`** when `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all true.  
  - *Evidence:* Devices `d`, `e`, and `f` were turned on (each rewarded +1) in R06 under these conditions.  

**Unresolved Alternatives:**  
- **Device `x`** may or may not be required under these conditions.  
  - *Observation:* Turning `x` on in R06 earned 0 reward, suggesting it might be unnecessary. However, this could also indicate an untested dependency (e.g., `x` might be required for a specific subset of attributes not observed here).  

**Excluded Possibilities:**  
- **Device `c` is not required** when `remote_attendees` is true.  
  - *Evidence:* `c` was turned off in R06 (rewarded) under `remote_attendees` = true, and no later steps required it.  

**Applicability:**  
This skill applies to bookings with `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` all true. It does not address scenarios where any of these attributes differ (e.g., no remote attendees or no breakout groups).  

**Citations:**  
- Trajectory R06: `c` turned off (rewarded), `d`, `e`, `f` turned on (rewarded), `x` turned on (no reward).  
- Task success = false, indicating unresolved discrepancies (e.g., `x` or missing devices).

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: ensures only devices a and b are on]
2. If `breakout_groups` is false, proceed with the following steps:  
   - Turn off device `c` if it is on.  
   - Turn on devices `d`, `e`, and `f` if they are off.  
3. Confirm the final state using the `ready()` call.

## Verification
- If `breakout_groups` is true:  
  - Final on-list must be exactly `["a", "b"]`.  
  - The `ready()` call must succeed.  
- If `breakout_groups` is false:  
  - Device `c` must be off.  
  - Devices `d`, `e`, and `f` must be on.  
  - The `ready()` call must succeed after this configuration.

## Constraints / Guardrails
- This rule applies **only when `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all true**.  
- When `breakout_groups` is true, the `breakout-group-device-control` skill takes precedence for devices a and b.  
- Conflicts with other attributes (e.g., `presentation`, `training`) are resolved by higher-level skills that extend this rule.  
- This skill does not address device requirements for other attributes (e.g., `remote_attendees`, `large_meeting`) when `breakout_groups` is true.

## Output
- If `breakout_groups` is true:  
  - Devices **a** and **b** are on.  
  - All other devices are off.  
  - The room is marked as ready (`ready()` call succeeds).  
- If `breakout_groups` is false:  
  - Device `c` is off.  
  - Devices `d`, `e`, and `f` are on.  
  - The room is marked as ready (`ready()` call succeeds).
