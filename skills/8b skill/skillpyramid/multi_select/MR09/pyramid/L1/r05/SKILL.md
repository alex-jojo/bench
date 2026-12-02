---
name: multi-select-mr09-r05
description: |
  Room Setup for Remote and Large Meetings with Breakout Groups
---

**Skill: Room Setup for Remote and Large Meetings with Breakout Groups**  
**Rules:**  
- **Device 'd' must be on** if `remote_attendees` is true (confirmed in R05, where turning it on earned a reward).  
- **Device 'f' must be on** if `breakout_groups` is true (confirmed in R05, where turning it on earned a reward).  
- **Device 'c' must be off** when `remote_attendees` is true and `breakout_groups` is true (R05: initial state had 'c' on, but it was turned off to match the target).  
- **Devices 'a' and 'b' remain on** regardless of attributes (observed in R05: they stayed on without modification).  

**Applicability:**  
This skill applies when `remote_attendees = true`, `breakout_groups = true`, and `large_meeting = true` (as in R05). It does not apply to cases where these attributes differ.  

**Unresolved Alternatives:**  
- Why are 'a' and 'b' left on? Could they be required by other attributes (e.g., `training` or `presentation`), but the booking here has `training = false` and `presentation = false`.  
- Could 'd' or 'f' be required by other attributes (e.g., `large_meeting`)? The evidence in R05 does not confirm this, but the policy allows for multiple attribute dependencies.  

**Evidence Cited:**  
- R05: Turning off 'c' and enabling 'd'/'f' aligned with the final successful state.  
- R05: Reward points were earned for modifying 'c', 'd', and 'f', confirming their role in the target setup.

## Workflow
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups = true | provides: device x off]  
2. Check if `remote_attendees` is true. If yes, ensure device 'd' is on.  
3. Check if `breakout_groups` is true. If yes, ensure device 'f' is on.  
4. If `remote_attendees` and `breakout_groups` are both true, ensure device 'c' is off.  
5. Leave devices 'a' and 'b' on regardless of attributes.  

## Verification
- Confirm device x is off (via reuse skill), device 'd' is on, device 'f' is on, device 'c' is off, and devices 'a' and 'b' are on in the final on-list.  
- No reward is earned for the reuse skill action, as it corrects an initial incorrect state.  

## Constraints / Guardrails
- Only applies when `remote_attendees = true`, `breakout_groups = true`, and `large_meeting = true`.  
- Assumes device x is part of the device catalog.  
- Does not affect other devices or attributes.  
- Assumes device 'd', 'f', and 'c' are valid device IDs.
