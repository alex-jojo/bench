---
name: multi-select-mr03-r09
description: |
  Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups
---

### Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups

**Supported Rules:**  
- **Reused Logic:**  
  [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: large_meeting = true, remote_attendees = true, breakout_groups = true, presentation = false, training = false | provides: conditional device enablement]  

**Unresolved Alternatives:**  
- **`e` (Lectern amplification):** Not required here due to `presentation = false` and `training = false`, which are explicitly excluded by the reused skill's conditions.  
- **`b` (Door occupancy sign) and `c` (Projector):** Not included in the final setup, as the reused skill's workflow does not mandate them for this specific attribute combination.  

**Evidence Cited:**  
- **Exclusion of `e`:** Confirmed by the reused skill's rule that `e` is only enabled when `presentation` or `training` is true.  
- **Inclusion of `d` and `f`:** Aligned with the reused skill's conditions for `remote_attendees` and `breakout_groups`.  
- **Always Required `a`:** Enabled via the reused skill's rule for `large_meeting = true`.  

**Trajectory Reference:**  
- **ID R09:** The failure to include `b` or `c` and the inclusion of `e` highlight the need to distinguish between required and optional devices based on attributes, which is now handled by the reused skill.  

This skill applies to scenarios where `large_meeting`, `remote_attendees`, and `breakout_groups` are true, and `presentation`/`training` are false. Alternative explanations (e.g., `e` for non-presentation use cases) remain possible but are not validated here.
