---
name: multi-select-mr04-r09
description: |
  Configure devices for large meetings with presentation using attribute-based rules
---

### Skill: Device Configuration for Large Meetings with Presentation  
**Rules:**  
[reuse skill: set-device-states-by-attributes | when: large_meeting is true and presentation is true | provides: attribute-based device state determination]  
- **Applicability:** This rule applies to bookings with `large_meeting: true`, `presentation: true`, and `remote_attendees: false`.  

**Evidence:**  
- In **R09**, the final on-list included `a` and `e` (rewarded as correct changes) and excluded `d` and `x` (initially on but turned off). The task succeeded, confirming these adjustments align with the target state.  
- **Excluded Alternative:** The policy does not require `d` or `x` for this configuration, as their initial state was corrected.  
- **Unresolved:** Other devices (e.g., `b`) remain on, but their status aligns with the initial state (no change needed). Further cases may reveal additional rules for `breakout_groups` or `training`.  

**Caveat:** This rule is provisional and applies only to the observed conditions. Other scenarios may require different device states.

**Workflow**  
1. **Trigger Condition:** Activate when `large_meeting: true` and `presentation: true` are both satisfied.  
2. **Invoke Reuse:** Call `set-device-states-by-attributes` to calculate target device states based on attributes.  
3. **Execute Adjustments:** Use `set_device(device, on)` to apply calculated states.  
4. **Confirm Completion:** Call `ready()` when all required devices match the target configuration.  

**Verification**  
- Validate that devices `a` and `e` are on, while `d` and `x` are off, matching the observed target state.  
- Ensure no unintended changes to devices not governed by the attribute rules.  

**Constraints / Guardrails**  
- Only applicable when `remote_attendees: false` (in-person only).  
- Does not handle `breakout_groups` or `training` configurations.  
- Prioritizes attribute-based rules over manual overrides.  

**Output**  
- Devices `a` and `e` are on; devices `d` and `x` are off, with other devices maintained in their initial state.
