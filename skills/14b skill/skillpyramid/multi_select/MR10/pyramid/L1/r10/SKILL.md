---
name: multi-select-mr10-r10
description: |
  Provisional Skill with Breakout Group Reuse
---

### Provisional Skill

**Observations from R10**:  
When `presentation`, `remote_attendees`, and `training` are all **true**, the following actions were taken:  
- Turned **a** and **c** on (rewarded).  
- Turned **x** off (rewarded).  
- Final on-list: `["a", "b", "c", "d"]`.  

**Supported Rule**:  
Devices **a** and **c** are likely required **on** when `presentation`, `remote_attendees`, and `training` are all **true**. Device **x** is likely required **off** under these conditions.  

**Unresolved Cases**:  
- The final state `["a", "b", "c", "d"]` did not achieve `task_success`, suggesting **b** or **d** may be incorrect, or another device (not in this trajectory) is required.  
- No evidence yet confirms whether **b** or **d** should be on/off under these conditions.  

**Untested Possibilities**:  
- Device **b** or **d** might be required **off** if `large_meeting` or `breakout_groups` were true, but these were false here.  
- Other devices (e.g., **e**, **f**) might be required in this configuration, but they were not addressed in this episode.  

**Excluded Possibilities**:  
- **x** being on under these conditions is unlikely (it was turned off and rewarded).  
- Turning **a** or **c** off under these conditions would likely fail (they were rewarded when turned on).  

**Note**: A single episode cannot confirm always/never rules. Further data is needed to resolve **b** and **d**'s status.

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: activate devices a and b]
2. If `breakout_groups` is true, delegate to the breakout group activation skill to ensure **a** and **b** are on.
3. If `breakout_groups` is false, proceed with the following:
   - Turn on device **a** if it is not already on.
   - Turn on device **c** if it is not already on.
   - Turn off device **x** if it is not already off.

## Verification
- Confirm that devices **a** and **c** are on, and **x** is off in the final `on-list`.
- If `breakout_groups` is true, ensure **a** and **b** are on as validated by the reused skill.
