---
name: multi-select-mr05-r09
description: |
  Provisional Skill for Device Configuration with Shared Lighting Logic
---

### Provisional Skill for Device Configuration with Shared Lighting Logic

**Supported Rules (Established by Observations):**  
- **Enable `c` (Projector)** when `presentation` is true.  
- **Enable `d` (Video conferencing terminal)** when `remote_attendees` is true.  
- **Delegate lighting/occupancy logic** to `enable-main-lighting-and-door-occupancy-for-large-meetings` when `large_meeting = true`.  
- **Enable `a` (Main lighting) and `b` (Door occupancy sign)** if both `presentation` and `remote_attendees` are true and `large_meeting = false`.  

**Applicability:**  
This configuration was successful in **trajectory R09**, where:  
- `presentation = true`,  
- `remote_attendees = true`,  
- `training = false`,  
- `large_meeting = false`,  
- `breakout_groups = false`.  

**Unresolved Alternatives:**  
- The inclusion of `a` (Main lighting) and `b` (Door occupancy sign) may depend on venue-specific policies not captured by the provided attributes.  
- No evidence rules out the possibility that `a` or `b` could be optional in similar scenarios (e.g., if lighting is ambient or the door sign is managed externally).  

**Untested Possibilities:**  
- Whether `a` or `b` is required when `remote_attendees = false` or `presentation = false`.  
- Whether other devices (e.g., `e`, `f`) might be required under overlapping conditions.  

**Conclusion:**  
This rule applies to the observed conditions but should not be generalized beyond the given attributes or context. Further data is needed to confirm or refine these inferences.

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: enable devices a and b]
2. If `large_meeting = false`, proceed:
   a. Enable `c` (Projector) if `presentation = true`
   b. Enable `d` (Video conferencing terminal) if `remote_attendees = true`
   c. Enable `a` (Main lighting) and `b` (Door occupancy sign) if both `presentation` and `remote_attendees` are true
3. Confirm devices are on the list before proceeding to other attribute-specific device selections

## Verification
- Devices `a` and `b` must be present in the final on-list if `large_meeting = true`
- Devices `c` and `d` must be present if their respective attributes are true
- No reward is given for enabling these devices if `large_meeting = false` and conditions are not met

## Constraints / Guardrails
- Only applies when `large_meeting = false` or conditions for `c`/`d` are met
- Delegates lighting/occupancy logic to shared skill when `large_meeting = true`
- Cannot be used as a standalone solution for meetings with other specific requirements
