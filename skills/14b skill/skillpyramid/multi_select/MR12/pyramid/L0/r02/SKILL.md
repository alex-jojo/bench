---
name: multi-select-mr12-r02
description: |
  Provisional Skill for Instance R02
---

### Provisional Skill for Instance R02

**Supported Rule:**  
When `breakout_groups` is **true**, enable the **Shared whiteboard link** (`f`). This was confirmed in trajectory R02, where breakout groups were planned, and device `f` was included in the successful on-list.

**Observations:**  
- The trajectory included `breakout_groups = true` and required device `f` ("Shared whiteboard link") to be enabled.  
- Other attributes (`presentation = false`, `remote_attendees = false`, `training = false`, `large_meeting = false`) did not trigger additional device requirements in this case.  

**Unresolved Alternatives:**  
- Devices `a` ("Main lighting") and `b` ("Door occupancy sign") were enabled here but may depend on other untested conditions (e.g., `large_meeting` or `remote_attendees`). No evidence rules out their necessity in other scenarios.  
- The policy does not confirm whether `f` is required **only** for `breakout_groups = true` or if it might also be needed for other attributes (e.g., `presentation = true`).  

**Caveats:**  
- A single example cannot establish an "always" or "never" rule. Device `f` is provisionally tied to `breakout_groups = true` based on this case.  
- Other devices (e.g., `a`, `b`) may have broader applicability not observed here.  

**Trajectory Evidence:**  
- R02: `breakout_groups = true` → `f` enabled (reward +1).  
- No other attributes triggered device requirements in this episode.
