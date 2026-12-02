---
name: multi-select-mr10-r17
description: |
  Device Configuration Based on Booking Attributes with Training Breakout Groups
---

**Skill: Device Configuration Based on Booking Attributes with Training Breakout Groups**  
- **Rules**:  
  1. **Device 'a'**: Required when `presentation` is true.  
  2. **Device 'd'**: Required when `large_meeting` is true.  
  3. **Device 'e'**: Must be off when `breakout_groups` is false.  
  4. **Devices 'b' and 'c'**: Always on, regardless of attributes.  

- **Applicability**:  
  - For `presentation: true`, `large_meeting: true`, and `breakout_groups: false`, the trajectory confirms devices 'a', 'd' are on, and 'e' is off.  
  - Devices 'b' and 'c' were already on in the initial state and remained unchanged, suggesting they are always required.  

- **Unresolved Alternatives**:  
  - **Device 'e'**: Could depend on other attributes (e.g., `remote_attendees`), but evidence only rules out its necessity when `breakout_groups` is false.  
  - **Devices 'b' and 'c'**: Could be conditionally required, but their unchanged state in the trajectory supports the "always on" interpretation.  

- **Evidence**:  
  - Trajectory R17: `presentation` and `large_meeting` triggered 'a' and 'd' to be on; `breakout_groups: false` caused 'e' to be turned off. Initial 'b' and 'c' remained on without intervention.  

- **Excluded Possibilities**:  
  - Device 'e' being on for `remote_attendees: true` is untested but not contradicted.  
  - Devices 'b' and 'c' being conditionally off is ruled out by their unchanged state.

## Workflow
1. [reuse skill: activate-a-b-deactivate-y | when: `training` is true and `breakout_groups` is true | provides: 'a' and 'b' on, 'y' off]  
2. Turn on device **d** if it is off (triggered by `large_meeting: true`)  
3. Turn off device **e** if it is on (triggered by `breakout_groups: false`)  
4. Ensure devices **b** and **c** remain on  

## Verification
- Confirm `d` is on if `large_meeting` is true  
- Confirm `e` is off if `breakout_groups` is false  
- Confirm `b` and `c` are always on  

## Constraints / Guardrails
- Only applies when `training` and `breakout_groups` are true for the activate-a-b-deactivate-y reuse  
- Preserves existing rules for other attribute combinations  
- Does not modify devices outside specified rules (e.g., 'x', 'f')  
- Assumes `activate-a-b-deactivate-y` is available and correctly implemented
