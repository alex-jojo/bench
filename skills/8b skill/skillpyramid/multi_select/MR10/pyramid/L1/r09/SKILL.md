---
name: multi-select-mr10-r09
description: |
  Skill: Provisional Room Setup Rule for Large Meetings with Shared Configuration
---

### Skill: Provisional Room Setup Rule for Large Meetings with Shared Configuration  
**Rule:** When `large_meeting` is true, **turn on devices `a` and `c`**, and **turn off devices `d` and `x`**. Device `b` is always on.  

**Evidence for Inclusion:**  
- In trajectory **R09**, the booking had `large_meeting: true`, and the final on-list included `a`, `b`, and `c` (with `d` and `x` turned off). This matches the rule.  
- The steps show that `a` and `c` were explicitly turned on (rewarded), while `d` and `x` were turned off (rewarded).  

**Unresolved Alternatives:**  
- **Device `a`** could be tied to `presentation: true` (since `presentation` is also true in this case), but this is **not tested** in other scenarios.  
- **Device `c`** might relate to `training: false` (e.g., training requires it, but it was turned on here), but this is **not ruled out**.  
- **Device `d` and `x`** could depend on `remote_attendees: false` (since they were turned off), but this is **not confirmed** in other cases.  

**Excluded Possibilities:**  
- **Device `b`** was already on initially and remained on, so it is **always required** (not dependent on any attributes).  
- No evidence supports keeping `d` or `x` on for `large_meeting`.  

**Limitation:**  
This rule applies to **this specific instance** and cannot be generalized to all cases (e.g., `large_meeting` might require different devices in other contexts).

## Workflow
1. [reuse skill: activate-a-b-deactivate-y | when: `training` and `breakout_groups` are true | provides: device `a` and `b` on, device `y` off]
2. Turn on device **c** if it is off  
3. Turn off device **d** if it is on  
4. Turn off device **x** if it is on
