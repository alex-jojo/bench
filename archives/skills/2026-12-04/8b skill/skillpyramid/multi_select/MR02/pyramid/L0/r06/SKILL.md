---
name: multi-select-mr02-r06
description: |
  Skill: Provisional Device Setup Rule for Training, Large Meetings, and Remote Attendees
---

### Skill: Provisional Device Setup Rule for Training, Large Meetings, and Remote Attendees

**Supported Rules:**  
For bookings with `training = true`, `large_meeting = true`, and `remote_attendees = true`, the following devices are required to be **on**: `d`, `e`, `f`, and `x`. Devices `a` and `b` are left as-is (initially on, no change). Device `c` is explicitly turned off, indicating it is **never required** under these conditions.  

**Applicability:**  
This rule applies when the booking attributes match the above criteria (`training`, `large_meeting`, and `remote_attendees` are all true). It is based on the observed corrections in trajectory R06, where these devices were adjusted to match the target state.  

**Unresolved Alternatives:**  
The final `ready()` call failed (`task_success = false`), suggesting an unaccounted device or configuration requirement. Possible unresolved cases include:  
1. A missing device (e.g., `g` or `h`) that should be on/off based on `breakout_groups = true`.  
2. A conflicting policy rule not captured in the observed steps.  
3. An initial device state discrepancy not addressed (e.g., `a` or `b` might require adjustment).  

**Evidence Cited:**  
- Trajectory R06: `set_device(c, false)` (reward 1) and `set_device(d, true)`/`e`, `f`, `x` (all reward 1) confirm these devices were corrected.  
- Final `on` list: `a`, `b`, `d`, `e`, `f`, `x` matches the adjusted state.  
- `task_success = false` indicates an unmet requirement, possibly involving additional devices or constraints.  

**Note:** This rule is provisional and applies only to the observed conditions. It does not generalize to all scenarios (e.g., `breakout_groups = false`).
