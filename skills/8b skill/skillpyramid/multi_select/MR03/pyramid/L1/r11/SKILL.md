---
name: multi-select-mr03-r11
description: |
  Provisional device requirements for large meetings with remote attendees, leveraging attribute-based rules
---

**Skill: Provisional Device Requirements for Large Meetings with Remote Attendees**

**Supported Rules:**  
[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: `large_meeting = true` and `remote_attendees = true` | provides: conditional device enablement]

**Applicability:**  
These rules apply to the recorded conditions: `large_meeting = true`, `remote_attendees = true`, `training = false`, `presentation = false`, and `breakout_groups = false`. The trajectory (R11) confirms that enabling devices `d`, `b`, `e`, and `a` resulted in a successful final setup.  

**Unresolved Alternatives:**  
- **Door occupancy sign (b)** could be required for `large_meeting` regardless of `remote_attendees`, but the evidence here ties it to `large_meeting` specifically.  
- **Lectern amplification (e)** might be optional in some contexts (e.g., no presentation), but the trajectory includes it for `large_meeting`.  
- **Main lighting (a)** could be always required, but the policy allows conditional rules.  

**Evidence Cited:**  
- Trajectory R11: Enabled `d` (remote_attendees), `b` (large_meeting), `e` (large_meeting), and `a` (large_meeting).  
- Final `ready()` call succeeded with these devices, confirming their necessity under the given conditions.  

**Excluded Possibilities:**  
- **Shared whiteboard link (f)** and **background music (x)** are not required here, as the outcome does not include them.  
- **Decorative lights (y)** are not mentioned in the trajectory, so their relevance remains untested.  

This skill is provisional and applies only to the specific conditions in R11. Alternative explanations may exist for device requirements in other scenarios.
