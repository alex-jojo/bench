---
name: multi-select-mr08-r16
description: |
  Skill: Device Configuration for Presentation with Remote Attendees
---

### Skill: Device Configuration for Presentation with Remote Attendees

**Supported Rule**:  
When `presentation` is **true** and `remote_attendees` is **true**, the following devices must be **on**: `a`, `b`, `c`, `d`. Devices `f` and `x` must be **off**. This applies regardless of other attributes (`training`, `large_meeting`, `breakout_groups`).  

**Applicability**:  
This rule is triggered by the combination of `presentation: true` and `remote_attendees: true` in the booking. The trajectory confirms this by turning on `a`, `b`, `c`, and `d` (which were initially off for `a`, `b`, `c`) and turning off `f` and `x` (which were initially on). The final state matches the target, achieving `task_success`.  

**Evidence**:  
- **Trajectory R16**:  
  - Initial `on`: `d`, `f`, `x`.  
  - Steps turned on `a`, `b`, `c` (rewarded) and turned off `f`, `x` (rewarded).  
  - Final `on`: `a`, `b`, `c`, `d` (confirmed by `ready()` call).  
  - Task success indicates the target state aligns with this configuration.  

**Unresolved Alternatives**:  
- **Untested Possibility**: Could other attributes (e.g., `training`, `large_meeting`) influence device states?  
  - **Evidence Rules Out**: The booking explicitly sets `training: false`, `large_meeting: false`, and `breakout_groups: false`, which do not affect the observed device states. The policy specifies device rules based on at most two attributes, and this rule is consistent with `presentation` and `remote_attendees`.  
- **Alternative Explanation**: Could `d` be required for a different attribute (e.g., `large_meeting`)?  
  - **Evidence Rules Out**: `large_meeting` is explicitly `false`, and `d` was already on initially, suggesting it is required independently of this attribute.  

**Limitation**:  
This rule applies only to the specific combination of `presentation` and `remote_attendees`. Other attribute combinations may require different configurations, which are not tested here.
