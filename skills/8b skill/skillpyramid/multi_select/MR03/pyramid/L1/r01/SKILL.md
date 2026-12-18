---
name: multi-select-mr03-r01
description: |
  Provisional Skill: Device Requirements for Large Meetings with Presentations
---

### Provisional Skill: Device Requirements for Large Meetings with Presentations

**Supported Rules:**  
- [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: `large_meeting = true` and `presentation = true` | provides: Conditional device enablement for large meetings with presentations]

**Applicability:**  
This rule set applies to bookings where:  
- `large_meeting` is true (group size described as large),  
- `presentation` is true (planned presentation),  
- `remote_attendees` is false (all in-person),  
- `training` is false (regular meeting),  
- `breakout_groups` is false (group stays together).  

**Evidence from Trajectory (R01):**  
- Enabled devices `a`, `b`, `c`, and `e` were part of the successful final on-list.  
- Rewards for `enable_device` calls for these devices were granted, confirming their inclusion.  
- The final `ready()` call succeeded, validating the setup.  

**Unresolved Alternatives:**  
- **Door occupancy sign (b):** While the trajectory includes it for `large_meeting`, the policy does not explicitly link `large_meeting` to this device. This could be an untested possibility.  
- **Main lighting (a):** Its inclusion may depend on default assumptions (e.g., always on) rather than explicit attributes.  

**Excluded Possibilities:**  
- **Video conferencing terminal (d):** Not required since `remote_attendees` is false.  
- **Shared whiteboard link (f):** Not required as `breakout_groups` is false.  
- **Background music (x):** Not mentioned in the request or trajectory.  

**Note:** This skill is provisional and applies to the specific conditions in the trajectory. Alternative explanations (e.g., `b` or `a` being optional) remain possible but are not ruled out by the evidence.
