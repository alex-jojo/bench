---
name: room-setup-large-training-remote
description: |
  Skill: Room Setup for Large Training with Remote Attendees and Breakout Group Handling
---

### Skill: Room Setup for Large Training with Remote Attendees and Breakout Group Handling  
**Supported Rules:**  
- **Device 'a' and 'b' are required to be on** when `large_meeting` and `remote_attendees` are true, and `training` is true.  
- **Device 'f' is required to be off** under the same conditions (`large_meeting`, `remote_attendees`, and `training` all true).  
- **Device x is required to be off** when `breakout_groups` is true.  

**Applicability:**  
This rule set applies to bookings with `large_meeting=true`, `remote_attendees=true`, `training=true`, and `breakout_groups=false`. It also handles `breakout_groups=true` scenarios by delegating device x management to a specialized skill.  

**Unresolved Alternatives:**  
- The policy may involve other devices (e.g., 'c' or 'g') not tested in this case.  
- The requirement for 'f' to be off could depend on additional attributes (e.g., `presentation` or `breakout_groups`), which were not tested here.  

**Evidence Cited:**  
- Step 1-3: Turning on 'a' and 'b' (rewarded) and turning off 'f' (rewarded) aligns with the final state.  
- Step 4: `ready()` succeeded, confirming the target state matched the policy.  
- **Excluded:** Device 'd' and 'e' remained on, suggesting they are either always required or unaffected by the tested attributes.  

**Limitation:**  
This rule set is derived from a single episode and cannot generalize to all scenarios (e.g., meetings without training or smaller groups).  

## Workflow  
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
2. Check if `large_meeting`, `remote_attendees`, and `training` are all true.  
3. If true, turn on devices 'a' and 'b'.  
4. If true, turn off device 'f'.  
5. Confirm all required devices are in the correct state and call `ready()`.  

## Verification  
- Confirm device x is off if `breakout_groups` is true.  
- Confirm devices 'a' and 'b' are on and device 'f' is off under the specified conditions.  
- Ensure `ready()` succeeds to validate the final state matches the policy.  

## Constraints / Guardrails  
- Only applies when `large_meeting`, `remote_attendees`, and `training` are true.  
- Delegates device x management to a specialized skill when `breakout_groups` is true.  
- Assumes devices 'a', 'b', 'f', and 'x' are part of the device catalog.
