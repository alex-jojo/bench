---
name: multi-select-mr09-r18
description: |
  Provisional Skill: Remote Training Setup with Breakout Group Compliance
---

### Provisional Skill: Remote Training Setup with Breakout Group Compliance  
**Rule:** When `remote_attendees` is true and `training` is true, devices **a** and **b** must be on, device **c** must stay on (as it was initially), and device **x** must be off if `breakout_groups` is true.  

**Applicability:**  
- **Devices a and b** were turned on in the episode, earning rewards, suggesting they are required for remote training.  
- **Device c** was initially on but was turned off, leading to task failure (task_success: false). This implies **c should stay on** for this booking configuration.  
- **Device x** must be explicitly turned off if `breakout_groups` is true, per the shared policy.  

**Unresolved Alternatives:**  
- Could **e** be required for training? The initial state had it on, but the policy may require it to be off.  
- Could other devices (not tested in this episode) be critical for the setup?  

**Evidence Cited:**  
- Episode R18: Turning off **c** (initially on) resulted in failure, suggesting it should be on.  
- Rewards for setting **a** and **b** to on indicate their necessity for remote training.  
- The final state (a, b, e on) did not meet the target, implying missing or incorrect device states.  

**Excluded Possibility:**  
- The policy does not require **c** to be off in this case. Turning it off was a mistake.  

**Limitation:**  
This rule applies to the specific booking attributes in R18. Other configurations (e.g., large_meeting: true) may require different device states.  

## Workflow  
1. Check if `remote_attendees` is true and `training` is true.  
2. If true, ensure devices **a** and **b** are on.  
3. Ensure device **c** remains on (as it was initially).  
4. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
5. Device **e** may be left on if it aligns with the policy, but further evidence is needed.  

## Verification  
- Confirm devices **a** and **b** are on.  
- Confirm device **c** is on.  
- If `breakout_groups` is true, confirm device **x** is off (via shared skill enforcement).  
- No reward is earned for this action, as it corrects an initial incorrect state.  

## Constraints / Guardrails  
- Only applies when `remote_attendees` and `training` are true.  
- If `breakout_groups` is true, device **x** must be off regardless of other conditions.  
- Assumes devices **a**, **b**, **c**, and **x** are part of the device catalog.  
- Does not affect other devices or attributes.  
- Relies on `device-x-off-breakout-groups` to enforce device **x** off state when `breakout_groups` is true.
