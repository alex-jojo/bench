---
name: multi-select-mr09-r02
description: |
  Provisional Skill: Device Configuration for Remote Training Meetings with Reused Breakout Group Rule
---

### Provisional Skill: Device Configuration for Remote Training Meetings with Reused Breakout Group Rule  
**Supported Rules:**  
1. **Projector (device f)** must be **on** when `remote_attendees` is true and `training` is true.  
   - *Evidence:* In this case, `remote_attendees` and `training` were both true. Setting `f` to on earned a reward (step 2), indicating it was required.  
   - *Unresolved:* The policy does not explicitly state whether `f` is required for other combinations (e.g., large meetings without training).  

**Excluded Possibility:**  
- The initial state (`a`, `b`, `d`, `x`) did not require `a` to be on. Turning it off (step 1) was correct, as no rule links `a` to the booking attributes.  

**Unresolved Alternatives:**  
- The task failure may stem from an unconfigured device (e.g., `c` or `e`) not matching the policy. The final on-list (`b`, `d`, `f`) lacks devices that might be required for `large_meeting` or `breakout_groups`.  
- The policy may require additional devices for `breakout_groups`, but the evidence does not specify which.  

**Applicability:**  
This skill applies to bookings with `remote_attendees` and `training` true, but not to cases where `breakout_groups` requires additional devices beyond `f`.  

**Citations:**  
- Trajectory ID `R02`: Step 2 confirms `f` adjustment.  
- Task success `false` indicates unmet requirements for other devices.

## Workflow
1. Check if `remote_attendees` and `training` are both true.  
2. If true, ensure projector (device f) is on.  
3. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
4. Verify final on-list matches policy requirements.

## Verification
- Confirm projector (device f) is on when `remote_attendees` and `training` are true.  
- Confirm device x is off when breakout_groups is true via reused skill.  
- No reward is earned for this action, as it corrects an initial incorrect state.  

## Constraints / Guardrails
- Only applies when `remote_attendees` and `training` are true.  
- Relies on `device-x-off-breakout-groups` for breakout group device x management.  
- Assumes device f and x are part of the device catalog.  

## Output
- Projector (device f) is on for remote training.  
- Device x is off when breakout_groups is true, via delegated skill.
