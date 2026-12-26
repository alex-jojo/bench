---
name: multi-select-mr01-r16
description: |
  Skill: Device Configuration for Presentation with Remote Attendees using attribute-driven rules
---

### Skill: Device Configuration for Presentation with Remote Attendees  
**Rule**: [reuse skill: attribute-driven-device-configuration | when: presentation: true and remote_attendees: true | provides: configure a, b, c to on and all others to off]  

**Applicability**:  
- **Supported by**: Trajectory R16 (ID: R16). The setup process turned on **a, b, c** (required for presentation/remote attendance) and turned off **d, f, x** (initially on but not needed). The final state matched the target, achieving `task_success`.  
- **Unresolved**: The policy’s dependency on other attributes (e.g., `training`, `large_meeting`) is not tested here. For example, if `training` were true, might additional devices be required? This remains untested.  

**Excluded Possibilities**:  
- **Rule out**: Devices **d, f, x** being required in this configuration. They were initially on but were explicitly turned off, indicating they are not part of the target state for this booking.  
- **Unresolved**: Could `breakout_groups` or `large_meeting` influence device states? The current case has both false, but no evidence exists to confirm or deny their impact.  

**Caveat**: This rule applies to the specific combination of `presentation: true` and `remote_attendees: true`. It does not generalize to all scenarios (e.g., `training: true` or `large_meeting: true`).
