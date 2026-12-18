---
name: multi-select-mr07-r09
description: |
  Provisional Skill: Device Requirements for Presentations and Remote Attendance with Reuse
---

### Provisional Skill: Device Requirements for Presentations and Remote Attendance with Reuse

**Supported Rules:**  
- **Device 'a' (Main lighting):** Always required.  
- **Device 'c' (Projector):** Required when `presentation` is true.  
- **Device 'd' (Video conferencing terminal):** Required when `remote_attendees` is true.  
- **Device 'b' (Door occupancy sign):** Required when either `presentation` or `remote_attendees` is true.  

**Applicability:**  
For a meeting with `presentation = true`, `remote_attendees = true`, `training = false`, `large_meeting = false`, and `breakout_groups = false`, the required devices are **a, b, c, d**. This aligns with the observed trajectory (R09) where these devices were enabled and the final state was successful.  

**Unresolved Alternatives:**  
- **Device 'b' (Door occupancy sign):** Could be required based on other attributes (e.g., `large_meeting` or `training`), but this case does not test those scenarios.  
- **Device 'e' (Lectern amplification):** Not enabled here, but its necessity depends on attributes like `training` or `breakout_groups`, which are not tested in this instance.  

**Evidence Cited:**  
- Trajectory R09 enabled `b, a, c, d` for `presentation = true` and `remote_attendees = true`.  
- The final `ready()` call succeeded, confirming these devices as required.  
- No evidence rules out alternative configurations (e.g., `b` being required for `training` or `large_meeting`).  

**Conclusion:**  
This skill applies to the specific conditions in R09. Other scenarios (e.g., `remote_attendees = true` without `presentation`) require further testing.

[reuse skill: attribute-to-device-mappings | when: presentation = true and remote_attendees = true | provides: c, d, b, a]
