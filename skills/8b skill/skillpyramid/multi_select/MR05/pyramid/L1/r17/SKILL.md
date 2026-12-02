---
name: multi-select-mr05-r17
description: |
  Skill: Device Configuration for Meetings with Presentation and Remote Attendees (with breakout group fallback)
---

### Skill: Device Configuration for Meetings with Presentation and Remote Attendees (with breakout group fallback)  

**Supported Rules:**  
1. **Breakout Group Fallback**:  
   - [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]  
   - *Evidence*: Consistent requirement for devices **a** and **b** to be **on** and **d** and **x** to be **off** when `breakout_groups = true`. This overrides other attribute-specific rules in such cases.  

2. **Projector (Device 'a')**: Required when `presentation` is true.  
   - *Evidence*: In this case, `presentation` was true, and device 'a' was turned on (initially off). The reward for setting 'a' to on confirms it was incorrect initially and required.  

3. **Microphone (Device 'd')**: Required when `remote_attendees` is true.  
   - *Evidence*: `remote_attendees` was true, and device 'd' was turned on (initially off). The reward for setting 'd' to on confirms it was incorrect initially and required.  

4. **Basic Lighting/Displays (Devices 'b' and 'c')**: Required for `large_meeting` (true).  
   - *Evidence*: Devices 'b' and 'c' were already on in the initial state and remained on. No reward was earned for toggling them, implying they were correct from the start.  

5. **Screen (Device 'e')**: Must be off when `breakout_groups` is false.  
   - *Evidence*: Device 'e' was initially on but was explicitly turned off. The reward for turning it off confirms it was incorrect initially and required.  

**Unresolved Alternatives:**  
- **Device 'e' dependency**: While `breakout_groups` being false correlates with turning off 'e', the policy could allow exceptions (e.g., if a screen is required for remote attendees). However, this case rules out such a scenario.  

**Excluded Possibilities:**  
- Device 'e' was not required to be on for `remote_attendees` or `presentation`. The action to turn it off confirms it was unnecessary here.  

**Applicability:**  
This skill applies to bookings with `presentation` and `remote_attendees` true, `training` false, and `breakout_groups` false. It also handles `breakout_groups` true by delegating to the canonical breakout group configuration.  

**Citation:**  
Trajectory R17 confirms the rules for devices 'a', 'd', 'b', 'c', and 'e' under the given booking attributes. The final `ready()` call succeeds with the described configuration.
