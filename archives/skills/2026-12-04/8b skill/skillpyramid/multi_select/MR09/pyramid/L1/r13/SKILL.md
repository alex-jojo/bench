---
name: multi-select-mr09-r13
description: |
  Provisional Skill: Device Configuration Based on Booking Attributes with Reuse
---

### Provisional Skill: Device Configuration Based on Booking Attributes

**Supported Rules:**  
1. **Training Sessions (training = true):** Devices `b` and `c` must be turned **on**.  
   - *Evidence:* In the trajectory (R13), `training: true` coincided with turning `b` and `c` on (steps 1–2). These devices were initially off and required activation to meet the target state.  
   - *Applicability:* This rule applies when `training` is true, regardless of other attributes.  

2. **Breakout Groups (breakout_groups = true):**  
   [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: ensures device x is off]  
   - *Evidence:* In the trajectory (R13), `breakout_groups: true` coincided with turning `x` off (step 3). The initial state had `x` on, but it was explicitly disabled to align with the target state.  
   - *Applicability:* This rule applies when `breakout_groups` is true, regardless of other attributes.  

3. **Default State for `a` and `d`:** These devices are left as-is (initially on).  
   - *Evidence:* `a` and `d` were already on in the initial state and remained on in the final target state (R13). No changes were required.  
   - *Applicability:* This rule assumes `a` and `d` are always required to stay on unless explicitly overridden by other attributes.  

**Unresolved Alternatives:**  
- **Remote Attendees (remote_attendees):** The rule for `remote_attendees` is untested. While `remote_attendees: false` in this case, the trajectory does not provide evidence about how this attribute affects device states.  
- **Large Meetings (large_meeting):** The rule for `large_meeting` is untested. The trajectory’s `large_meeting: false` aligns with the final state, but no explicit connection to device configuration is observed.  

**Excluded Possibilities:**  
- **Device `x` being on:** The evidence rules out `x` being on in this case. The final target state required `x` to be off, confirming that `breakout_groups: true` overrides its initial state.  
- **Unrelated Attributes:** Attributes like `presentation` and `large_meeting` do not appear to influence device states in this instance, as no changes were made to devices associated with these attributes.  

**Caveats:**  
This skill is provisional and derived from a single episode (R13). It does not establish universal rules (e.g., "training always requires `b` and `c`") but reflects observed patterns in this context. Alternative explanations (e.g., `a` and `d` being required for `presentation`) remain plausible but untested.
