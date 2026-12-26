---
name: multi-select-mr07-r20
description: |
  Skill: Device Configuration Based on Booking Attributes with Shared Breakout Groups Rule
---

### Skill: Device Configuration Based on Booking Attributes

**Supported Rules:**  
1. **Training Sessions (training = true):**  
   - Devices `a`, `c`, and `e` must be **on**.  
   - *Evidence:* These devices were initially off but were explicitly turned on during the trajectory (steps 1–3). The task success confirms their final state as on.  

2. **Large Meeting Size (large_meeting = false):**  
   - Devices `x` and `y` must be **off**.  
   - *Evidence:* These devices were initially on but were explicitly turned off during the trajectory (steps 4–5). The task success confirms their final state as off.  

3. **Breakout Groups (breakout_groups = true):**  
   - [reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups is true | provides: devices a and b on]  
   - *Evidence:* This rule delegates to the shared capability ensuring devices `a` and `b` are on when `breakout_groups` is true, as required by multiple booking configurations.  

4. **Remote Attendees (remote_attendees = true):**  
   - No direct rule is established for devices `x` or `y` here. The trajectory does not provide evidence to confirm or refute their dependency on this attribute.  

**Unresolved Alternatives:**  
- **Presentation (presentation = true):**  
  - Devices `b`, `d`, and `f` (initially on) are not explicitly tied to this attribute. Their state may depend on other rules or defaults.  

**Excluded Possibilities:**  
- **Large Meeting (large_meeting = false):**  
  - The evidence rules out the possibility that `x` and `y` should remain on in this case.  
- **Remote Attendees (remote_attendees = true):**  
  - The trajectory does not support the claim that `x` and `y` must stay on for remote attendees.  

**Applicability:**  
These rules apply only to the specific booking attributes in this instance. A single example cannot establish universal "always" or "never" rules. Other configurations may require additional testing.  

**Cited Evidence:**  
- Trajectory ID: R20  
- Observations: Steps 1–5 (device state changes) and final `ready()` call.
